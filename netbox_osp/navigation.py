from netbox.plugins import PluginMenu, PluginMenuItem, PluginMenuButton

ospcable_buttons = [
    PluginMenuButton(
        link='plugins:netbox_osp:ospcable_add',
        title='Add',
        icon_class='mdi mdi-plus-thick',
        color='green'
    )
]

fiberstrand_buttons = [
    PluginMenuButton(
        link='plugins:netbox_osp:fiberstrand_add',
        title='Add',
        icon_class='mdi mdi-plus-thick',
        color='green'
    )
]

menu = PluginMenu(
    label='室外设施 (OSP)',
    groups=(
        ('线缆管理', (
            PluginMenuItem(
                link='plugins:netbox_osp:ospcable_list',
                link_text='光缆 (Cables)',
                buttons=ospcable_buttons
            ),
            PluginMenuItem(
                link='plugins:netbox_osp:fiberstrand_list',
                link_text='纤芯 (Fiber Strands)',
                buttons=fiberstrand_buttons
            ),
        )),
    ),
    icon_class='mdi mdi-cable-data'
)
