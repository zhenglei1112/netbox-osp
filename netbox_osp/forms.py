from django import forms
from netbox.forms import NetBoxModelForm, NetBoxModelFilterSetForm, NetBoxModelImportForm
from utilities.forms.fields import DynamicModelChoiceField, TagFilterField, CSVModelChoiceField
from .models import OSPCable, FiberStrand

class OSPCableForm(NetBoxModelForm):
    class Meta:
        model = OSPCable
        fields = ('name', 'fiber_count', 'length', 'tags')

class OSPCableFilterForm(NetBoxModelFilterSetForm):
    model = OSPCable
    name = forms.CharField(required=False)
    tag = TagFilterField(model)

class OSPCableImportForm(NetBoxModelImportForm):
    class Meta:
        model = OSPCable
        fields = ('name', 'fiber_count', 'length', 'tags')

class FiberStrandForm(NetBoxModelForm):
    cable = DynamicModelChoiceField(queryset=OSPCable.objects.all())
    
    class Meta:
        model = FiberStrand
        fields = ('cable', 'number', 'tube_color', 'fiber_color', 'status', 'tags')

class FiberStrandFilterForm(NetBoxModelFilterSetForm):
    model = FiberStrand
    cable_id = DynamicModelChoiceField(queryset=OSPCable.objects.all(), required=False)
    status = forms.MultipleChoiceField(choices=FiberStrand.status.field.choices, required=False)

class FiberStrandImportForm(NetBoxModelImportForm):
    cable = CSVModelChoiceField(
        queryset=OSPCable.objects.all(),
        to_field_name='name',
        help_text='归属光缆名称'
    )

    class Meta:
        model = FiberStrand
        fields = ('cable', 'number', 'tube_color', 'fiber_color', 'status', 'tags')
