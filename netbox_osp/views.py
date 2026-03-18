from netbox.views import generic
from . import filtersets, forms, models, tables

# OSPCable Views
class OSPCableListView(generic.ObjectListView):
    queryset = models.OSPCable.objects.all()
    table = tables.OSPCableTable
    filterset = filtersets.OSPCableFilterSet
    filterset_form = forms.OSPCableFilterForm
    template_name = 'netbox_osp/ospcable_list.html'

class OSPCableView(generic.ObjectView):
    queryset = models.OSPCable.objects.all()

class OSPCableEditView(generic.ObjectEditView):
    queryset = models.OSPCable.objects.all()
    form = forms.OSPCableForm

class OSPCableDeleteView(generic.ObjectDeleteView):
    queryset = models.OSPCable.objects.all()

# FiberStrand Views
class FiberStrandListView(generic.ObjectListView):
    queryset = models.FiberStrand.objects.all()
    table = tables.FiberStrandTable
    filterset = filtersets.FiberStrandFilterSet
    filterset_form = forms.FiberStrandFilterForm
    template_name = 'netbox_osp/fiberstrand_list.html'

class FiberStrandView(generic.ObjectView):
    queryset = models.FiberStrand.objects.all()

class FiberStrandEditView(generic.ObjectEditView):
    queryset = models.FiberStrand.objects.all()
    form = forms.FiberStrandForm

class FiberStrandDeleteView(generic.ObjectDeleteView):
    queryset = models.FiberStrand.objects.all()
