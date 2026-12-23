from load import *
import collections,csv
held=list(L.keys())
devids=list(cfg['ref27'].keys())
SUB={}
for p in 'xy_pulleys_idlers xy_belts x_linear_rail y_linear_rails z_rails bed_plate_carrier toolhead extruder_gears_guidler z_motor_leadscrew xy_motors_drivers extruder_motor'.split(): SUB[p]='motion/mechanical'
for p in 'hotend_thermistor hotend_heater hotend_fan heatbreak_ptfe nozzle part_cooling_fan bed_heater bed_thermistor bed_thermal_fuse'.split(): SUB[p]='thermal/hotend'
for p in 'umbilical_wiring power_supply dc_power_wiring controller_board mains_power_input z_endstop filament_runout_sensor host_computer'.split(): SUB[p]='electrical'
for p in 'firmware_config_macros slicer_settings'.split(): SUB[p]='configuration'
SUB['filament_material']='material'
ev={r['id']:(r['evidence_status'],r['reason']) for r in csv.DictReader(open(E+'cause_coding/case_evidence_coding.csv'))}
miss={}
for r in csv.DictReader(open(E+'cause_coding/coded_misses_final.csv')): miss[(r['run'],r['id'])]=r['cause_final'] or r['cause']
runs=sorted(set(k[0] for k in miss)); 
def rel(strong_pick,i):
    g=gold[i]
    if strong_pick is None: return 'no answer'
    if strong_pick in acc[i]: return 'accepted alternative'
    if strong_pick in ('firmware_config_macros','slicer_settings') and SUB.get(g)!='configuration': return 'drift to configuration'
    if strong_pick in ('umbilical_wiring','power_supply','dc_power_wiring','controller_board','host_computer') and SUB.get(g)!='electrical': return 'drift to upstream electrical'
    if SUB.get(strong_pick)==SUB.get(g): return 'neighbour in same subsystem'
    return 'other subsystem'
def freq(c,ids):
    return collections.Counter(first(c,i) for i in ids if first(c,i))
def compare(weak,strong,ids,label,missrun=None):
    ids=[i for i in ids if i in cfg[weak] and i in cfg[strong]]
    w=[i for i in ids if ex(weak,i) and not ex(strong,i)]
    s=[i for i in ids if ex(strong,i) and not ex(weak,i)]
    fw=freq(weak,ids); top3w=[p for p,_ in fw.most_common(3)]
    out={'label':label,'n':len(ids),'weak':weak,'strong':strong,'weak_total':sum(ex(weak,i) for i in ids),'strong_total':sum(ex(strong,i) for i in ids),'weak_only':len(w),'strong_only':len(s)}
    out['rel']=collections.Counter(rel(first(strong,i),i) for i in w)
    out['rank']=collections.Counter((cfg[strong][i].index(gold[i])+1 if gold[i] in cfg[strong][i][:3] else '>3') for i in w)
    out['gold_sub']=collections.Counter(SUB.get(gold[i],'?') for i in w)
    out['strong_sub_all']=collections.Counter(SUB.get(gold[i],'?') for i in s)
    out['weak_default_hit']=sum(first(weak,i) in top3w for i in w); out['weak_top_picks']=fw.most_common(3)
    out['evidence']=collections.Counter(ev.get(i,('n/c',))[0] for i in w)
    if missrun: out['coded']=collections.Counter(miss.get((missrun,i),'n/c') for i in w)
    out['cases']=[(i,gold[i],first(weak,i),first(strong,i),rel(first(strong,i),i),ev.get(i,('',''))[1][:90]) for i in w]
    return out
