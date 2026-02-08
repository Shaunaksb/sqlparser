from rest_framework.views import APIView
from rest_framework.response import Response
from core.validator import validate_sql

class ValidateSQLView(APIView):
    def post(self, request):
        sql_content = request.data.get('sql', '')
        dialect = request.data.get('dialect', 'ansi')

        if not sql_content:
            return Response({"error": "No SQL content provided"}, status=400)

        results = validate_sql(sql_content, dialect=dialect)

        return Response({
            "results": results
        })