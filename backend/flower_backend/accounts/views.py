from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import User, EmailOTP
from .serializers import RegisterSerializer
from .utils import generate_otp, send_otp_email

from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import LoginSerializer
from rest_framework.permissions import IsAuthenticated

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            email = serializer.validated_data['email']

            if User.objects.filter(email=email).exists():
                return Response(
                    {"error": "Email already registered"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            user = serializer.save()
            user.is_active = True
            user.is_verified = False
            user.save()

            # OTP logic
            otp = generate_otp()
            EmailOTP.objects.create(email=email, otp=otp)
            send_otp_email(email, otp)

            return Response(
                {"message": "OTP sent to email"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class VerifyOTPView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')

        try:
            otp_obj = EmailOTP.objects.get(email=email, otp=otp)
            user = User.objects.get(email=email)

            user.is_verified = True
            user.save()

            otp_obj.delete()

            return Response(
                {"message": "Email verified successfully"},
                status=status.HTTP_200_OK
            )

        except EmailOTP.DoesNotExist:
            return Response(
                {"error": "Invalid OTP"},
                status=status.HTTP_400_BAD_REQUEST
            )
class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.validated_data['user']

            refresh = RefreshToken.for_user(user)

            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token),
                "email": user.email
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class TestProtected(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({"message": "You are authenticated"})
