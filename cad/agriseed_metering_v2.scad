// AGRISEED v2 — parametric seed-metering assembly study
// Units: mm. Placeholder geometry only; NOT manufacturing-ready.
// Validate seed pocket dimensions using measured seed distribution.
$fn=100;
disc_d=118; disc_t=5; hub_d=16; pocket_count=16;
pocket_d=7.5; pocket_depth=2.2; pitch_radius=47;
housing_d=138; housing_h=12; radial_clearance=1.0;
shaft_d=8; outlet_w=22; outlet_l=30;
hopper_top_d=104; hopper_throat_d=34; hopper_h=68;
mount_x=170; mount_y=120; mount_t=5;
show_exploded=false;
module disc(){ difference(){ cylinder(d=disc_d,h=disc_t); translate([0,0,-.2]) cylinder(d=hub_d,h=disc_t+.4); for(i=[0:pocket_count-1]) rotate([0,0,i*360/pocket_count]) translate([pitch_radius,0,disc_t-pocket_depth]) cylinder(d=pocket_d,h=pocket_depth+.2); } }
module housing(){ difference(){ cylinder(d=housing_d,h=housing_h); translate([0,0,1]) cylinder(d=disc_d+2*radial_clearance,h=housing_h); translate([housing_d/2-9,-outlet_w/2,-.1]) cube([outlet_l,outlet_w,housing_h+.2]); translate([0,0,-.1]) cylinder(d=shaft_d+1,h=housing_h+.2); } }
module hopper(){ difference(){ translate([0,0,housing_h]) cylinder(d1=hopper_throat_d,d2=hopper_top_d,h=hopper_h); translate([0,0,housing_h-.1]) cylinder(d1=hopper_throat_d-3,d2=hopper_top_d-4,h=hopper_h+.2); } }
module mount(){ difference(){ translate([-mount_x/2,-mount_y/2,-mount_t]) cube([mount_x,mount_y,mount_t]); for(x=[-65,65],y=[-40,40]) translate([x,y,-mount_t-.1]) cylinder(d=6.5,h=mount_t+.2); } }
module agitator(){ translate([0,0,housing_h+hopper_h-12]) union(){ cylinder(d=8,h=32,center=true); for(a=[0:120:240]) rotate([0,0,a]) translate([18,0,0]) cube([32,4,5],center=true); } }
module assembly(){ color("gainsboro") mount(); color("silver") housing(); if(show_exploded) translate([0,0,disc_t+4]) color("steelblue") disc(); else translate([0,0,2]) color("steelblue") disc(); color("lightgray",.65) hopper(); color("orange") agitator(); }
assembly();
