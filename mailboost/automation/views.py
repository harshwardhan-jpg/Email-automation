from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import AutomationWorkflow, AutomationExecution


@login_required
def automation_list(request):
    """List all automation workflows."""
    workflows = AutomationWorkflow.objects.filter(user=request.user)
    return render(request, 'automation/list.html', {'workflows': workflows})


@login_required
def automation_add(request):
    """Create a new automation workflow."""
    if request.method == 'POST':
        name = request.POST.get('name')
        trigger_type = request.POST.get('trigger_type')
        template_id = request.POST.get('email_template')
        delay_duration = request.POST.get('delay_duration')
        status = request.POST.get('status', 'draft')
        
        from templates_manager.models import EmailTemplate
        template = get_object_or_404(EmailTemplate, pk=template_id, user=request.user)
        
        workflow = AutomationWorkflow.objects.create(
            user=request.user,
            name=name,
            trigger_type=trigger_type,
            email_template=template,
            delay_duration=int(delay_duration) if delay_duration else 0,
            status=status
        )
        messages.success(request, 'Automation workflow created successfully!')
        return redirect('automation_list')
    else:
        from templates_manager.models import EmailTemplate
        templates = EmailTemplate.objects.filter(user=request.user)
        return render(request, 'automation/add.html', {'templates': templates})


@login_required
def automation_edit(request, pk):
    """Edit an automation workflow."""
    workflow = get_object_or_404(AutomationWorkflow, pk=pk, user=request.user)
    
    if request.method == 'POST':
        workflow.name = request.POST.get('name')
        workflow.trigger_type = request.POST.get('trigger_type')
        template_id = request.POST.get('email_template')
        delay_duration = request.POST.get('delay_duration')
        workflow.status = request.POST.get('status')
        
        from templates_manager.models import EmailTemplate
        if template_id:
            workflow.email_template = get_object_or_404(EmailTemplate, pk=template_id, user=request.user)
        
        workflow.delay_duration = int(delay_duration) if delay_duration else 0
        workflow.save()
        messages.success(request, 'Automation workflow updated successfully!')
        return redirect('automation_list')
    else:
        from templates_manager.models import EmailTemplate
        templates = EmailTemplate.objects.filter(user=request.user)
        return render(request, 'automation/edit.html', {'workflow': workflow, 'templates': templates})


@login_required
def automation_delete(request, pk):
    """Delete an automation workflow."""
    workflow = get_object_or_404(AutomationWorkflow, pk=pk, user=request.user)
    workflow.delete()
    messages.success(request, 'Automation workflow deleted successfully!')
    return redirect('automation_list')