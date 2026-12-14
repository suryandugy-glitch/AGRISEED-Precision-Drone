from pathlib import Path
import csv, sys, math
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "firmware"))
from spacing_controller import SpacingController, Inputs
def main():
    controller=SpacingController(spacing_m=2.0); rows=[]; t=0.0; x=0.0; dt=0.1
    for k in range(600):
        speed=1.7+0.45*math.sin(k/45.0); dx=speed*dt; x+=dx; t+=dt
        pending=controller.state.name=="WAITING_FOR_PASSAGE"
        inp=Inputs(along_track_distance_m=x,passage_detected=pending and (k%2==0))
        event=controller.update(dx,inp,t)
        rows.append({"time_s":round(t,2),"x_m":round(x,3),"speed_mps":round(speed,3),"commanded_release":bool(event),"state":controller.state.name})
    out=Path(__file__).with_name("sample_output.csv")
    with out.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    print(f"Wrote {out}; commanded releases={sum(r['commanded_release'] for r in rows)}")
if __name__=="__main__": main()
