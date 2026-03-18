# NetBox OSP Plugin

用来管理OTN Outside Plant（室外设施 / 室外布线 ）电信/光纤网络。

## 功能特性
- **光缆管理 (OSPCable)**: 管理室外光缆实体。
- **纤芯管理 (FiberStrand)**: 自动生成基于 TIA-598 标准的纤芯色谱。

## 安装指南
1. 将 `netbox_osp` 放到 NetBox 的插件目录。
2. 在 `configuration.py` 的 `PLUGINS` 中添加 `netbox_osp`。
3. 运行 `python manage.py migrate`。
