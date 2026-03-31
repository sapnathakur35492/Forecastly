from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .services import generate_market_segmentation, parse_segmentation_response, validate_segmentation
from reports.models import Report


@api_view(['POST'])
@permission_classes([AllowAny])
def generate_segmentation(request):
    market_name = request.data.get('market_name', '').strip()
    if not market_name:
        return Response({"error": "Market name is required"}, status=400)

    # Ensure format: "User Input Market" with professional title casing
    market_name = market_name.title()
    if not market_name.lower().endswith(" market"):
        market_name = f"{market_name} Market"
    else:
        base = market_name[:-7].strip()
        market_name = f"{base} Market"

    raw_text = generate_market_segmentation(market_name)
    parsed_json = parse_segmentation_response(raw_text)

    # Validate: max 4 segments, max 6 subsegments, "Others" always last
    validated_json = validate_segmentation(parsed_json)

    # Double-check after validation
    segs = validated_json.get("segments", [])
    if len(segs) > 4:
        return Response({"error": "AI output validation failed. Please try again."}, status=500)
    for seg in segs:
        subs = seg.get("subsegments", [])
        if len(subs) > 6:
            return Response({"error": "AI output validation failed. Please try again."}, status=500)
        if subs and subs[-1].lower().strip() != "others":
            return Response({"error": "AI output validation failed. Please try again."}, status=500)

    report = Report.objects.create(
        market_name=market_name,
        segments_data=validated_json
    )

    return Response({
        "report_id": report.report_id,
        "market_name": market_name,
        "market_summary": validated_json.get("market_summary", ""),
        "segments": validated_json.get("segments", [])
    })
