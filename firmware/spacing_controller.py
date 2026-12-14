"""AGRISEED reference spacing controller. Not flight-control firmware."""
from dataclasses import dataclass
from enum import Enum, auto
class State(Enum):
    READY = auto()
    WAITING_FOR_PASSAGE = auto()
    FAULT = auto()
@dataclass
class Inputs:
    along_track_distance_m: float
    inside_active_track: bool = True
    in_turn: bool = False
    navigation_valid: bool = True
    attitude_valid: bool = True
    battery_ok: bool = True
    actuator_ready: bool = True
    passage_detected: bool = False
class SpacingController:
    def __init__(self, spacing_m: float, passage_timeout_s: float = 0.8):
        if spacing_m <= 0: raise ValueError("spacing_m must be positive")
        self.spacing_m=spacing_m; self.accumulated_m=0.0; self.next_target_index=0
        self.state=State.READY; self.events=[]; self.fault_reason=None; self.passage_timeout_s=passage_timeout_s
    def update(self, delta_distance_m: float, inputs: Inputs, now_s: float):
        if delta_distance_m < 0: self._fault("negative distance increment"); return None
        if self.state is State.FAULT: return None
        if not (inputs.navigation_valid and inputs.attitude_valid and inputs.battery_ok): self._fault("safety input invalid"); return None
        if not inputs.inside_active_track or inputs.in_turn: return None
        if self.state is State.WAITING_FOR_PASSAGE:
            pending=self.events[-1]
            if inputs.passage_detected:
                pending["passage_confirmed"]=True; pending["passage_time_s"]=now_s; self.state=State.READY
            elif now_s-pending["command_time_s"] > self.passage_timeout_s: self._fault("passage confirmation timeout")
            return None
        self.accumulated_m += delta_distance_m
        if self.accumulated_m + 1e-9 >= self.spacing_m:
            if not inputs.actuator_ready: self._fault("actuator not ready"); return None
            self.accumulated_m -= self.spacing_m; self.next_target_index += 1
            event={"target_index":self.next_target_index,"command_time_s":now_s,"distance_since_previous_target_m":self.spacing_m,"passage_confirmed":False,"passage_time_s":None}
            self.events.append(event); self.state=State.WAITING_FOR_PASSAGE; return event
        return None
    def _fault(self, reason): self.state=State.FAULT; self.fault_reason=reason
    def reset_fault(self): self.state=State.READY; self.fault_reason=None
