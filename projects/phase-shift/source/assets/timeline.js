// One clock for the visual system and original score. Sources: Lemo technique §3 / PDoom chapter organization.
export const DURATION=30,FPS=30,BPM=128,BEAT=60/BPM,SECTION=BEAT*8;
export const STAGES=['ACCRETION','RESONANCE','LATTICE','KNOT','CRYSTAL','NOVA','BLOOM','PHASE SHIFT'];
export const CUES=Array.from({length:8},(_,i)=>({t:i*SECTION,shape:i,bar:i*2}));
export const SILENCES=[[18.515625,18.75],[22.265625,22.5]];
