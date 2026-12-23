from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from django.utils import timezone

from subscribers.models import Subscriber
from automation.models import AutomationWorkflow, AutomationExecution
from templates_manager.models import EmailTemplate


class Command(BaseCommand):
    help = "Send pending automated emails based on configured workflows"

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true", dest="dry_run", help="Simulate without sending emails")
        parser.add_argument("--verbose", action="store_true", dest="verbose", help="Print detailed info")
        parser.add_argument("--hours", type=int, default=24, dest="hours", help="Hours window (default: 24)")

    def handle(self, *args, **options):
        dry_run = options["dry_run"]
        verbose = options["verbose"]
        hours = options["hours"]
        self.stdout.write(self.style.SUCCESS(f"Starting (dry_run={dry_run}, hours={hours}h)"))
        workflows = AutomationWorkflow.objects.filter(status="active")
        self.stdout.write(f"Found {workflows.count()} active workflows")
        total_sent = 0
        total_skipped = 0
        for workflow in workflows:
            self.stdout.write(f"Processing: {workflow.name} ({workflow.trigger_type})")
            subscribers = Subscriber.objects.filter(user=workflow.user, subscription_status="active")
            if workflow.trigger_type == "birthday":
                subscribers = subscribers.none()
                self.stdout.write("  (Birthday - implement date_of_birth check)")
            for subscriber in subscribers:
                execution, created = AutomationExecution.objects.get_or_create(
                    workflow=workflow, subscriber=subscriber,
                    defaults={"triggered_at": timezone.now(), "status": "pending"},
                )
                if execution.status != "pending":
                    if verbose:
                        self.stdout.write(f"  Skip {subscriber.email} - already {execution.status}")
                    total_skipped += 1
                    continue
                if dry_run:
                    if verbose:
                        self.stdout.write(f"  [DRY RUN] Would send to {subscriber.email}")
                    total_sent += 1
                    execution.status = "sent"
                    execution.sent_at = timezone.now()
                    execution.save()
                    continue
                try:
                    template = workflow.email_template
                    if not template:
                        self.stdout.write(self.style.WARNING(f"No template for {workflow.name}"))
                        continue
                    subject = template.subject or f"MailBoost: {workflow.trigger_type} email"
                    context = {"subscriber": subscriber, "workflow": workflow, "site": getattr(settings, "SITE_URL", "http://127.0.0.1:8000")}
                    try:
                        html_message = render_to_string(template.template_name or "emails/welcome.html", context)
                    except Exception:
                        html_message = f"<html><body><h3>Hello {subscriber.full_name or subscriber.email}</h3><p>This is your {workflow.trigger_type} email from MailBoost.</p></body></html>"
                    plain_message = f"Hello {subscriber.full_name or subscriber.email},\nThis is your {workflow.trigger_type} email from MailBoost."
                    send_mail(
                        subject=subject,
                        message=plain_message,
                        from_email=getattr(settings, "DEFAULT_FROM_EMAIL", "noreply@mailboost.com"),
                        recipient_list=[subscriber.email],
                        html_message=html_message,
                        fail_silently=False,
                    )
                    execution.status = "completed"
                    execution.sent_at = timezone.now()
                    execution.save()
                    if verbose:
                        self.stdout.write(self.style.SUCCESS(f"  \u2713 Sent to {subscriber.email}"))
                    total_sent += 1
                except Exception as e:
                    execution.status = "failed"
                    execution.save()
                    self.stdout.write(self.style.ERROR(f"  \u2717 Failed {subscriber.email}: {str(e)}"))
        self.stdout.write(f"\n{'='*60}")
        self.stdout.write(self.style.SUCCESS(f"Completed: {total_sent} sent, {total_skipped} skipped"))
        self.stdout.write(f"{'='*60}")