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

class OSPCableBulkImportView(generic.BulkImportView):
    queryset = models.OSPCable.objects.all()
    model = models.OSPCable
    model_form = forms.OSPCableImportForm
    table = tables.OSPCableTable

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

class FiberStrandBulkImportView(generic.BulkImportView):
    queryset = models.FiberStrand.objects.all()
    model = models.FiberStrand
    model_form = forms.FiberStrandImportForm
    table = tables.FiberStrandTable
