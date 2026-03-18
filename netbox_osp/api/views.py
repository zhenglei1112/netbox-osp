from netbox.api.viewsets import NetBoxModelViewSet
from .. import filtersets, models
from . import serializers

class OSPCableViewSet(NetBoxModelViewSet):
    queryset = models.OSPCable.objects.prefetch_related('tags')
    serializer_class = serializers.OSPCableSerializer
    filterset_class = filtersets.OSPCableFilterSet

class FiberStrandViewSet(NetBoxModelViewSet):
    queryset = models.FiberStrand.objects.prefetch_related('cable', 'tags')
    serializer_class = serializers.FiberStrandSerializer
    filterset_class = filtersets.FiberStrandFilterSet
