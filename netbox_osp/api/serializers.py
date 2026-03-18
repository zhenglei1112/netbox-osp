from rest_framework import serializers
from netbox.api.serializers import NetBoxModelSerializer
from ..models import OSPCable, FiberStrand

class OSPCableSerializer(NetBoxModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name='plugins-api:netbox_osp-api:ospcable-detail')

    class Meta:
        model = OSPCable
        fields = ('id', 'url', 'display', 'name', 'fiber_count', 'length', 'tags', 'custom_fields', 'created', 'last_updated')

class FiberStrandSerializer(NetBoxModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name='plugins-api:netbox_osp-api:fiberstrand-detail')
    cable = OSPCableSerializer(nested=True)

    class Meta:
        model = FiberStrand
        fields = ('id', 'url', 'display', 'cable', 'number', 'tube_color', 'fiber_color', 'status', 'tags', 'custom_fields', 'created', 'last_updated')
