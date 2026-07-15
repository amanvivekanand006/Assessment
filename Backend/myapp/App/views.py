from rest_framework.views import APIView
from rest_framework.response import Response
from App.services.comparison_service import ComparisonService


class DisagreementAPIView(APIView):

    def get(self, request):
        reason = request.query_params.get("reason")
        sort = request.query_params.get("sort")
        org = request.query_params.get("org")

        service = ComparisonService()

        data = service.compare(reason=reason, sort=sort, org=org)

        return Response(data)