


from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.contrib.auth import authenticate
from .models import CustomUser
from .serializers import UserSerializer
from django.contrib.auth.hashers import make_password



@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    data = request.data
    print("📩 Raw signup request data:", data)

    mapped_data = {
        'first_name': data.get('first_name') or data.get('firstName'),
        'last_name': data.get('last_name') or data.get('lastName'),
        'username': data.get('username') or data.get('userName'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'role': data.get('role', 'student'),
        'parent_email': data.get('parent_email') or data.get('parentEmail'),
        'password': data.get('password'),
    }

    print("✅ Mapped signup data:", mapped_data)

    # Validate required fields
    for key in ['first_name', 'last_name', 'username', 'email', 'password', 'role']:
        if not mapped_data[key]:
            print(f"❌ Missing field: {key}")
            return Response({"error": f"{key.replace('_', ' ').title()} is required"}, status=400)

    # Check duplicates
    from .models import CustomUser
    if CustomUser.objects.filter(username=mapped_data['username']).exists():
        print("❌ Username already taken")
        return Response({"error": "Username already taken"}, status=400)
    if CustomUser.objects.filter(email=mapped_data['email']).exists():
        print("❌ Email already registered")
        return Response({"error": "Email already registered"}, status=400)

    try:
        user = CustomUser.objects.create(
            first_name=mapped_data['first_name'],
            last_name=mapped_data['last_name'],
            username=mapped_data['username'],
            email=mapped_data['email'],
            phone=mapped_data['phone'],
            role=mapped_data['role'],
            parent_email=mapped_data['parent_email'],
            password=make_password(mapped_data['password']),
        )
        print("✅ User created successfully:", user.username)
        return Response({"message": "User registered successfully!"}, status=201)

    except Exception as e:
        print("🔥 SIGNUP ERROR:", str(e))
        import traceback
        traceback.print_exc()  # full error details
        return Response({"error": "Signup failed. Try again."}, status=400)



# @api_view(["POST"])
# @permission_classes([AllowAny])
# def login_user(request):
#     """Handles login with role validation"""
#     username = request.data.get("username")
#     password = request.data.get("password")
#     role = request.data.get("role")
#     parent_email = request.data.get("parent_email")

#     if not username or not password or not role:
#         return Response({"error": "All fields are required"}, status=400)

#     user = authenticate(username=username, password=password)
#     if not user:
#         return Response({"error": "Invalid username or password"}, status=400)

#     # ✅ Role validation
#     if user.role != role:
#         return Response({"error": f"Invalid role for this account ({user.role})"}, status=400)

#     # ✅ Parent login requires valid student email
#     if role == "parent":
#         if not parent_email:
#             return Response({"error": "Student email is required for parent login"}, status=400)
#         student_exists = CustomUser.objects.filter(
#             email=parent_email, role="student"
#         ).exists()
#         if not student_exists:
#             return Response({"error": "No student found with this email"}, status=400)

#     user_data = UserSerializer(user).data
#     return Response({"message": "Login successful", "user": user_data}, status=200)


@api_view(["POST"])
@permission_classes([AllowAny])
def login_user(request):
    username = request.data.get("username")
    password = request.data.get("password")
    role = request.data.get("role")
    parent_email = request.data.get("parent_email") or request.data.get("childEmail")

    if not username or not password or not role:
        return Response({"error": "All fields are required"}, status=400)

    user = authenticate(username=username, password=password)
    if not user:
        return Response({"error": "Invalid username or password"}, status=400)

    if user.role != role:
        return Response({"error": f"Invalid role for this account ({user.role})"}, status=400)

    if role == "parent":
        if not parent_email:
            return Response({"error": "Student email is required for parent login"}, status=400)
        student_exists = CustomUser.objects.filter(
            email=parent_email, role="student"
        ).exists()
        if not student_exists:
            return Response({"error": "No student found with this email"}, status=400)

    user_data = UserSerializer(user).data
    return Response({"message": "Login successful", "user": user_data}, status=200)
