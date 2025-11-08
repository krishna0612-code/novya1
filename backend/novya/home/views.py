# home/views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Contact
import json

@csrf_exempt
def contact_submit(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            name = data.get("name", "").strip()
            email = data.get("email", "").strip()
            reason = data.get("reason", "").strip()
            message = data.get("message", "").strip()

            if not name or not email or not reason or not message:
                return JsonResponse({"error": "All fields are required."}, status=400)

            contact = Contact.objects.create(
                name=name,
                email=email,
                reason=reason,
                message=message
            )

            return JsonResponse({"success": "Message received successfully!"}, status=201)

        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON data"}, status=400)

    return JsonResponse({"error": "Only POST method allowed"}, status=405)



#***********************************************************************************************
# home/views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import FreeDemoRequest
import json

@csrf_exempt
def free_demo_submit(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            name = data.get("name", "").strip()
            email = data.get("email", "").strip()
            phone = data.get("phone", "").strip()
            course = data.get("course", "").strip()
            preferred_time = data.get("preferredTime", "").strip()
            message = data.get("message", "").strip()

            if not all([name, email, phone, course, preferred_time]):
                return JsonResponse({"error": "All required fields must be filled"}, status=400)

            FreeDemoRequest.objects.create(
                name=name,
                email=email,
                phone=phone,
                course=course,
                preferred_time=preferred_time,
                message=message
            )

            return JsonResponse({"success": "Demo booked successfully!"}, status=201)

        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON format"}, status=400)
    return JsonResponse({"error": "Only POST requests are allowed"}, status=405)
