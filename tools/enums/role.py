from enum import StrEnum


class Role(StrEnum):
    STORAGE = "storage"
    CONTROL_PLANE = "control-plane"
    HYPERVISOR = "hypervisor"
    WORKER = "worker"
    BAY = "bay"
    CLUSTER = "cluster"
    SWITCH = "switch"
    WORKSTATION = "workstation"
    CONSOLE = "console"
    UNKNOWN = "unknown"
