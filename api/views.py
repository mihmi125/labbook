from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from catalog.demo_data import DEMO_RESOURCES


class ResourceDemoView(APIView):
    def get(self, request):
        return Response(DEMO_RESOURCES)


class EchoDemoView(APIView):
    def post(self, request):
        message = request.data.get("message")
        if not isinstance(message, str) or not message.strip():
            return Response(
                {"message": ["Sisesta mittetühi tekst."]},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response({"received": message}, status=status.HTTP_200_OK)