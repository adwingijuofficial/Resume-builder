from django.shortcuts import render


def home(request):
    """Render the resume builder form."""
    return render(request, 'index.html')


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
            'skills': request.POST.get('skills', ''),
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
            # Achievements
            'ach1': request.POST.get('ach1', ''),
        }
        return render(request, 'resume.html', context)
    return render(request, 'index.html')