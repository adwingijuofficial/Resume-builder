from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def landing(request):
    """Render the landing page."""
    return render(request, 'landing.html')


@login_required
def home(request):
    """Render the home page with template selection."""
    template = request.GET.get('template', 'classic')
    return render(request, 'home.html', {'selected_template': template})


@login_required
def builder(request):
    """Render the resume builder form."""
    return render(request, 'index.html')


@login_required
def gen_resume(request):
    """Generate and display the resume page."""
    if request.method == 'POST':
        context = {
            # Profile
            'name': request.POST.get('name', ''),
            'title': request.POST.get('title', ''),
            'email': request.POST.get('email', ''),
            'phone': request.POST.get('phone', ''),
            'about': request.POST.get('about', ''),
            # Contact extras
            'location': request.POST.get('location', ''),
            'linkedin': request.POST.get('linkedin', ''),
            'github': request.POST.get('github', ''),
            # Skills
            'prog_langs': request.POST.get('prog_langs', ''),
            'frameworks': request.POST.get('frameworks', ''),
            'databases': request.POST.get('databases', ''),
            'dev_tools': request.POST.get('dev_tools', ''),
            'web_tech': request.POST.get('web_tech', ''),
            # Experience
            'company1': request.POST.get('company1', ''),
            'post1': request.POST.get('post1', ''),
            'duration1': request.POST.get('duration1', ''),
            'lin11': request.POST.get('lin11', ''),
            # Project
            'project1': request.POST.get('project1', ''),
            'durat1': request.POST.get('durat1', ''),
            'desc1': request.POST.get('desc1', ''),
            # Education
            'degree1': request.POST.get('degree1', ''),
            'college1': request.POST.get('college1', ''),
            'year1': request.POST.get('year1', ''),
        }
        return render(request, 'resume.html', context)
    return render(request, 'index.html')


def login_view(request):
    """Handle user login."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = User.objects.get(email=email)
            user = authenticate(request, username=user.username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, 'Invalid password.')
        except User.DoesNotExist:
            messages.error(request, 'No account found with this email.')

    return render(request, 'login.html')


def signup_view(request):
    """Handle user registration."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'signup.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return render(request, 'signup.html')

        username = email.split('@')[0]
        base_username = username
        counter = 1
        while User.objects.filter(username=username).exists():
            username = f"{base_username}{counter}"
            counter += 1

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        messages.success(request, 'Account created successfully! Please sign in.')
        return redirect('login')

    return render(request, 'signup.html')


def logout_view(request):
    """Handle user logout."""
    logout(request)
    return redirect('login')


@login_required
def profile(request):
    """Handle user profile dashboard."""
    # Get or create user profile for mobile number
    mobile = request.session.get('mobile', '')

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'update_profile':
            # Update personal information
            request.user.first_name = request.POST.get('first_name', '')
            request.user.last_name = request.POST.get('last_name', '')
            request.user.save()

            # Store mobile in session (since we're using default User model)
            mobile = request.POST.get('mobile', '')
            request.session['mobile'] = mobile

            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')

        elif action == 'change_password':
            # Change password
            current_password = request.POST.get('current_password')
            new_password = request.POST.get('new_password')
            confirm_password = request.POST.get('confirm_password')

            if not request.user.check_password(current_password):
                messages.error(request, 'Current password is incorrect.')
                return redirect('profile')

            if new_password != confirm_password:
                messages.error(request, 'New passwords do not match.')
                return redirect('profile')

            request.user.set_password(new_password)
            request.user.save()

            # Re-authenticate user after password change
            user = authenticate(request, username=request.user.username, password=new_password)
            if user:
                login(request, user)

            messages.success(request, 'Password changed successfully!')
            return redirect('profile')

        elif action == 'delete_account':
            # Delete account
            password = request.POST.get('password')

            if not request.user.check_password(password):
                messages.error(request, 'Password is incorrect.')
                return redirect('profile')

            request.user.delete()
            messages.success(request, 'Your account has been deleted.')
            return redirect('landing')

    return render(request, 'profile.html', {'mobile': mobile})