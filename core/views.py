from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from .models import Booking, Contact, Blog, TeamMember, Service
import urllib.parse


def index(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        package = request.POST.get('package')
        date = request.POST.get('date')
        guests = request.POST.get('guests', 1)

        Booking.objects.create(
            name=name, email=email, phone=phone,
            package=package, date=date, guests=guests
        )

        try:
            send_mail(
                subject='New Booking Request - ZynoveX',
                message=f"Name: {name}\nEmail: {email}\nPhone: {phone}\nPackage: {package}\nDate: {date}\nGuests: {guests}",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=['gkyuvi018@gmail.com'],
                fail_silently=True,
            )
        except Exception:
            pass

        msg = f"New Booking!\nName: {name}\nPhone: {phone}\nPackage: {package}\nDate: {date}"
        whatsapp_url = f"https://wa.me/94705514530?text={urllib.parse.quote(msg)}"
        return redirect(whatsapp_url)

    services = Service.objects.all()[:6]
    blogs = Blog.objects.filter(is_published=True)[:3]
    team = TeamMember.objects.all()[:4]
    return render(request, 'core/index.html', {
        'services': services,
        'blogs': blogs,
        'team': team,
    })


def about(request):
    team = TeamMember.objects.all()
    return render(request, 'core/about.html', {'team': team})


def feature(request):
    return render(request, 'core/feature.html')


def service(request):
    services = Service.objects.all()
    return render(request, 'core/service.html', {'services': services})


def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug)
    return render(request, 'core/service_detail.html', {'service': service})


def blogs(request):
    blogs = Blog.objects.filter(is_published=True)
    return render(request, 'core/blog.html', {'blogs': blogs})


def blog_detail(request, slug):
    blog = get_object_or_404(Blog, slug=slug, is_published=True)
    recent = Blog.objects.filter(is_published=True).exclude(id=blog.id)[:3]
    return render(request, 'core/blog_detail.html', {'blog': blog, 'recent': recent})


def team(request):
    team = TeamMember.objects.all()
    return render(request, 'core/team.html', {'team': team})


def team_detail(request, pk):
    member = get_object_or_404(TeamMember, pk=pk)
    return render(request, 'core/team_detail.html', {'member': member})


def Package(request):
    return render(request, 'core/package.html')


def Contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        contact_via = request.POST.get('contact_via', 'email')

        Contact.objects.create(name=name, email=email, phone=phone, message=message)

        try:
            send_mail(
                subject=f"New Contact from {name} - ZynoveX",
                message=f"Name: {name}\nEmail: {email}\nPhone: {phone}\n\n{message}",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=['gkyuvi018@gmail.com'],
                fail_silently=True,
            )
        except Exception:
            pass

        if contact_via == 'whatsapp':
            msg = f"Hello ZynoveX!\nI'm {name}\nPhone: {phone}\n\n{message}"
            whatsapp_url = f"https://wa.me/94705514530?text={urllib.parse.quote(msg)}"
            return redirect(whatsapp_url)

        return render(request, 'core/contact.html', {'success': True})

    return render(request, 'core/contact.html')
