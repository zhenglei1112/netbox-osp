from netbox.plugins import PluginConfig

class NetBoxOSPConfig(PluginConfig):
    name = 'netbox_osp'
    verbose_name = '室外设施 (OSP)'
    description = '管理室外光缆及物理基础设施'
    version = '0.1.0'
    base_url = 'osp'
    author = 'OSP Team'
    author_email = 'osp@example.com'
    min_version = '4.0'
    max_version = '4.99'

    def ready(self):
        super().ready()
        from . import signals

config = NetBoxOSPConfig
