from django.shortcuts import render, redirect

def form_page(request):
    return render(request, 'formapp/form.html')

def submit_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')

        return render(request, 'formapp/result.html', {
            'name': name,
            'email': email
        })

    return redirect('form_page')