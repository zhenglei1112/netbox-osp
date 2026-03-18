import django_tables2 as tables
from netbox.tables import NetBoxTable, ChoiceFieldColumn, columns
from .models import OSPCable, FiberStrand

class OSPCableTable(NetBoxTable):
    name = tables.Column(linkify=True)
    tags = columns.TagColumn(url_name='plugins:netbox_osp:ospcable_list')

    class Meta(NetBoxTable.Meta):
        model = OSPCable
        fields = ('pk', 'id', 'name', 'fiber_count', 'length', 'actions')
        default_columns = ('name', 'fiber_count', 'length')

class FiberStrandTable(NetBoxTable):
    cable = tables.Column(linkify=True)
    number = tables.Column()
    tube_color = ChoiceFieldColumn()
    fiber_color = ChoiceFieldColumn()
    status = ChoiceFieldColumn()

    class Meta(NetBoxTable.Meta):
        model = FiberStrand
        fields = ('pk', 'id', 'cable', 'number', 'tube_color', 'fiber_color', 'status', 'actions')
        default_columns = ('cable', 'number', 'tube_color', 'fiber_color', 'status')
