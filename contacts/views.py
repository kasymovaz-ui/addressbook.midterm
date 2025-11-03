from django.shortcuts import render, redirect
from django.views.generic import DetailView
from .models import Contact
from .forms import ContactForm

# 2. FBV: Список контактов
def contact_list(request):
    contacts = Contact.objects.all().order_by('last_name')
    return render(request, 'contacts/contact_list.html', {'contacts': contacts})

# 3. CBV: Один контакт
class ContactDetailView(DetailView):
    model = Contact
    template_name = 'contacts/contact_detail.html'
    context_object_name = 'contact'

# 4. FBV: Добавление контакта
def add_contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('contact_list')
    else:
        form = ContactForm()
    return render(request, 'contacts/add_contact.html', {'form': form})