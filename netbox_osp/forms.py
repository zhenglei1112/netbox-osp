from django import forms
from netbox.forms import NetBoxModelForm, NetBoxModelFilterSetForm
from utilities.forms.fields import DynamicModelChoiceField, TagFilterField
from .models import OSPCable, FiberStrand

class OSPCableForm(NetBoxModelForm):
    class Meta:
        model = OSPCable
        fields = ('name', 'fiber_count', 'length', 'tags')

class OSPCableFilterForm(NetBoxModelFilterSetForm):
    model = OSPCable
    name = forms.CharField(required=False)
    tag = TagFilterField(model)

class FiberStrandForm(NetBoxModelForm):
    cable = DynamicModelChoiceField(queryset=OSPCable.objects.all())
    
    class Meta:
        model = FiberStrand
        fields = ('cable', 'number', 'tube_color', 'fiber_color', 'status', 'tags')

class FiberStrandFilterForm(NetBoxModelFilterSetForm):
    model = FiberStrand
    cable_id = DynamicModelChoiceField(queryset=OSPCable.objects.all(), required=False)
    status = forms.MultipleChoiceField(choices=FiberStrand.status.field.choices, required=False)
