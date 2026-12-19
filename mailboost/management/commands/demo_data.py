from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from subscribers.models import Subscriber, ContactList


class Command(BaseCommand):
    help = "Create demo data for MailBoost"

    def handle(self, *args, **options):
        User = get_user_model()
        
        # Create admin user
        admin, created = User.objects.get_or_create(
            username='admin',
            email='admin@mailboost.com',
            defaults={'is_staff': True, 'is_superuser': True}
        )
        if created:
            admin.userprofile.user_type = 'admin'
            admin.userprofile.save()
        self.stdout.write(f"Admin user: {admin.username}")
        
        # Create regular user
        user, created = User.objects.get_or_create(
            username='marketer',
            email='marketer@mailboost.com',
            defaults={'is_staff': False, 'is_superuser': False}
        )
        if created:
            user.userprofile.user_type = 'user'
            user.userprofile.save()
        self.stdout.write(f"Regular user: {user.username}")
        
        # Create subscribers
        for i in range(1, 21):
            sub, created = Subscriber.objects.get_or_create(
                email=f'user{i}@example.com',
                defaults={
                    'user': user if i <= 5 else admin,
                    'full_name': f'Test User {i}',
                    'phone_number': f'+1-555-01{i:02d}',
                    'company_name': f'Company {i}',
                    'subscription_status': 'active' if i % 3 != 0 else 'unsubscribed',
                    'source': 'website',
                    'tags': 'test,demo'
                }
            )
            self.stdout.write(f"Subscriber: {sub.email} - {sub.get_subscription_status_display}")
        
        # Create contact lists
        for i, name in enumerate(['Newsletter', 'Customers', 'Leads', 'Students', 'Partners'], 1):
            cl, created = ContactList.objects.get_or_create(
                name=name,
                defaults={'description': f'Contact list for {name}', 'subscriber_count': 0}
            )
            self.stdout.write(f"Contact List: {cl.name} (count: {cl.subscriber_count})")
        
        # Assign subscribers to lists
        all_subscribers = Subscriber.objects.all()[:10]
        for idx, cl_name in enumerate(['Newsletter', 'Customers', 'Leads', 'Students', 'Partners']):
            cl, _ = ContactList.objects.get_or_create(name=cl_name)
            count = len(all_subscribers) // 5 + idx
            for sub in all_subscribers[:count]:
                cl.subscribers.add(sub)
            cl.subscriber_count = cl.subscribers.count()
            cl.save()
            self.stdout.write(f"  {cl_name}: {cl.subscriber_count} subscribers")
        
        self.stdout.write(self.style.SUCCESS("Demo data created successfully!"))
        self.stdout.write("=" * 50)
        self.stdout.write("Login credentials:")
        self.stdout.write(f"  Admin: admin / admin123")
        self.stdout.write(f"  User:  marketer / marketer123")
        self.stdout.write("=" * 50)