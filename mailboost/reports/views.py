from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from .models import CampaignReport, ReportExport
from .forms import ReportExportForm
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import openpyxl
from datetime import datetime


@login_required
def report_generate(request):
    """Generate a campaign report."""
    from campaigns.models import Campaign
    
    campaigns = Campaign.objects.filter(user=request.user)
    
    if request.method == 'POST':
        campaign_id = request.POST.get('campaign')
        report_type = request.POST.get('report_type')
        
        campaign = get_object_or_404(Campaign, pk=campaign_id, user=request.user)
        
        # Generate report filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'report_{campaign.name}_{timestamp}'
        
        if report_type == 'pdf':
            # Generate PDF report
            response_path = f'reports/{filename}.pdf'
            from reportlab.lib import colors
            from reportlab.lib.units import inch
            
            p = canvas.Canvas(response_path, pagesize=letter)
            width, height = letter
            
            # Title
            p.setFont('Helvetica-Bold', 16)
            p.drawString(50, height - 50, f'Campaign Report: {campaign.name}')
            
            # Details
            p.setFont('Helvetica', 12)
            p.drawString(50, height - 80, f'Subject: {campaign.subject}')
            p.drawString(50, height - 100, f'Campaign Date: {campaign.campaign_date}')
            p.drawString(50, height - 120, f'Status: {campaign.get_status_display()}')
            
            # Recipients
            p.drawString(50, height - 150, 'Recipients:')
            p.setFont('Helvetica', 10)
            recipients = campaign.recipients.all()[:10]
            for i, recipient in enumerate(recipients):
                p.drawString(70, height - 160 - i * 15, f'- {recipient.subscriber.email}')
            
            p.showPage()
            p.save()
            
            # Save to database
            import os
            full_path = os.path.join(settings.MEDIA_ROOT, response_path)
            with open(full_path, 'rb') as f:
                report_file = ContentFile(f.read())
            
            report = CampaignReport.objects.create(
                user=request.user,
                campaign=campaign,
                report_type='pdf',
                file_path=response_path,
                file_format='pdf'
            )
            
            messages.success(request, 'PDF report generated successfully!')
            return redirect('reports_list')
        
        elif report_type == 'excel':
            # Generate Excel report
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = f'Report - {campaign.name}'
            
            # Headers
            headers = ['Campaign Name', 'Subject', 'Campaign Date', 'Emails Sent', 
                      'Delivered', 'Opened', 'Clicked', 'Bounces', 'Unsubscribes']
            for col, header in enumerate(headers, 1):
                ws.cell(row=1, column=col, value=header)
            
            # Data
            analytics = campaign.analytics.first()
            if analytics:
                row = 2
                ws.cell(row=row, column=1, value=campaign.name)
                ws.cell(row=row, column=2, value=campaign.subject)
                ws.cell(row=row, column=3, value=str(campaign.campaign_date))
                ws.cell(row=row, column=4, value=analytics.emails_sent)
                ws.cell(row=row, column=5, value=analytics.emails_delivered)
                ws.cell(row=row, column=6, value=analytics.emails_opened)
                ws.cell(row=row, column=7, value=analytics.unique_clicks)
                ws.cell(row=row, column=8, value=analytics.bounces)
                ws.cell(row=row, column=9, value=analytics.unsubscribes)
            
            excel_path = f'reports/{filename}.xlsx'
            wb.save(excel_path)
            
            # Save to database
            import os
            full_path = os.path.join(settings.MEDIA_ROOT, excel_path)
            with open(full_path, 'rb') as f:
                report_file = ContentFile(f.read())
            
            report = CampaignReport.objects.create(
                user=request.user,
                campaign=campaign,
                report_type='excel',
                file_path=excel_path,
                file_format='xlsx'
            )
            
            messages.success(request, 'Excel report generated successfully!')
            return redirect('reports_list')
    
    return render(request, 'reports/generate.html', {'campaigns': campaigns})