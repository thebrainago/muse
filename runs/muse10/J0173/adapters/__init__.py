"""Ba adapter hệ mệnh lý với giao diện chung signal(person, event) -> SystemSignal."""

from . import human_design, manh_phai, tu_vi

ADAPTERS = {
    "manh_phai": manh_phai.signal,
    "tu_vi": tu_vi.signal,
    "human_design": human_design.signal,
}

__all__ = ["ADAPTERS", "human_design", "manh_phai", "tu_vi"]
