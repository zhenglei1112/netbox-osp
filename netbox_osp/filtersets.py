import django_filters
from netbox.filtersets import NetBoxModelFilterSet
from .models import OSPCable, FiberStrand

class OSPCableFilterSet(NetBoxModelFilterSet):
    class Meta:
        model = OSPCable
        fields = ['id', 'name', 'fiber_count']

    def search(self, queryset, name, value):
        if not value.strip():
            return queryset
        return queryset.filter(name__icontains=value)

class FiberStrandFilterSet(NetBoxModelFilterSet):
    cable_id = django_filters.ModelMultipleChoiceFilter(
        queryset=OSPCable.objects.all(),
        label='Cable (ID)',
    )

    class Meta:
        model = FiberStrand
        fields = ['id', 'number', 'status']

    def search(self, queryset, name, value):
        if not value.strip():
            return queryset
        return queryset.filter(cable__name__icontains=value)
