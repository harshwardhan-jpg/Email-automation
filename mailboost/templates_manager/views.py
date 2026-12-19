from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import EmailTemplate
from .forms import EmailTemplateForm


@login_required
def template_list(request):
    """List all email templates."""
    templates = EmailTemplate.objects.filter(user=request.user)
    
    search = request.GET.get('search', '')
    category_filter = request.GET.get('category', '')
    
    if search:
        templates = templates.filter(
            Q(name__icontains=search) | Q(title__icontains=search)
        )
    
    if category_filter:
        templates = templates.filter(category=category_filter)
    
    paginator = Paginator(templates, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search': search,
        'category_filter': category_filter,
    }
    return render(request, 'email_templates/list.html', context)


@login_required
def template_add(request):
    """Create a new template."""
    if request.method == 'POST':
        form = EmailTemplateForm(request.POST)
        if form.is_valid():
            template = form.save(commit=False)
            template.user = request.user
            template.save()
            messages.success(request, 'Template created successfully!')
            return redirect('template_list')
    else:
        form = EmailTemplateForm()
    
    return render(request, 'email_templates/add.html', {'form': form})


@login_required
def template_edit(request, pk):
    """Edit a template."""
    template = get_object_or_404(EmailTemplate, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = EmailTemplateForm(request.POST, instance=template)
        if form.is_valid():
            form.save()
            messages.success(request, 'Template updated successfully!')
            return redirect('template_list')
    else:
        form = EmailTemplateForm(instance=template)
    
    return render(request, 'email_templates/edit.html', {'form': form, 'template': template})


@login_required
def template_delete(request, pk):
    """Delete a template."""
    template = get_object_or_404(EmailTemplate, pk=pk, user=request.user)
    template.delete()
    messages.success(request, 'Template deleted successfully!')
    return redirect('template_list')


@login_required
def template_preview(request, pk):
    """Preview a template."""
    template = get_object_or_404(EmailTemplate, pk=pk, user=request.user)
    return render(request, 'email_templates/preview.html', {'template': template})