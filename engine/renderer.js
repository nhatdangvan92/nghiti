// Layered illustration: hand texture behind glass and thumb in front. Liquid remains dynamic.
class Renderer{
 constructor(canvas){this.canvas=canvas;this.c=canvas.getContext('2d');this.back=new Image();this.front=new Image();this.back.src=HAND_BACK;this.front.src=HAND_FRONT;this.textures={};for(const [name,src] of Object.entries(DRINK_TEXTURES)){let im=new Image();im.src=src;this.textures[name]=im;}this.resize();new ResizeObserver(()=>this.resize()).observe(canvas)}
 resize(){let r=this.canvas.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2);this.w=r.width;this.h=r.height;this.canvas.width=Math.max(1,Math.round(r.width*d));this.canvas.height=Math.max(1,Math.round(r.height*d));this.c.setTransform(d,0,0,d,0,0)}
 gradient(x,y,X,Y,stops){let g=this.c.createLinearGradient(x,y,X,Y);for(let [p,col] of stops)g.addColorStop(p,col);return g}
 shape(d,fill,stroke,width=1){let p=new Path2D(d);this.c.fillStyle=fill;this.c.fill(p);if(stroke){this.c.strokeStyle=stroke;this.c.lineWidth=width;this.c.stroke(p)}return p}
 oval(x,y,rx,ry,fill,stroke){let c=this.c;c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);c.fillStyle=fill;c.fill();if(stroke){c.strokeStyle=stroke;c.lineWidth=1.2;c.stroke()}}
 rect(x,y,w,h,r,fill){if(w<=0||h<=0)return;let c=this.c;c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=fill;c.fill()}
 hand(front){let c=this.c;let img=front?this.front:this.back;if(!front){let g=this.gradient(100,188,201,114,[[0,'#78513e'],[.38,'#aa795d'],[.68,'#bc896c'],[1,'#906349']]);this.shape('M 89 113 Q 116 135 131 153 L 251 296 L 317 257 L 205 146 Q 173 118 149 102 Z',g)}if(img.complete&&img.naturalWidth)c.drawImage(img,-76,-81,276,234.6);else if(front)this.shape('M 0 15 Q 15 8 40 25 L 75 38 Q 111 30 130 65 L 123 120 Q 90 108 65 80 Q 45 45 7 40 Q -9 31 0 15Z','#bb886e')}
 drinkKind(mode){return mode==='tea'?'tea':mode==='bacxiu'?'bacxiu':'coffee'}
 glassSpec(kind){return kind==='tea'?{top:-122,bottom:88,rim:73,foot:56}:{top:-144,bottom:91,rim:66,foot:51}}
 milkSwirls(y,innerBottom,rx,foot){let c=this.c;let h=Math.max(34,(innerBottom-y)*.46),baseY=y+12;for(let i=0;i<4;i++){let ox=-rx*0.55+i*rx*0.38,oy=baseY+i*10;let pw=rx*.55-(i*2);let p=new Path2D(`M ${ox-pw} ${oy} C ${ox-pw*0.45} ${oy-h*.22} ${ox+pw*.18} ${oy-h*.12} ${ox+pw*.38} ${oy+h*.08} C ${ox+pw*.52} ${oy+h*.22} ${ox+pw*.32} ${oy+h*.38} ${ox-pw*.1} ${oy+h*.45} C ${ox-pw*.45} ${oy+h*.48} ${ox-pw*.75} ${oy+h*.2} ${ox-pw} ${oy} Z`);
   c.fillStyle=this.gradient(ox,oy-h*.2,ox+pw,oy+h*.45,[[0,'#fff7f0d0'],[.55,'#fff1e6b5'],[1,'#f8e4d57a']]);c.fill(p)}
 let veil=this.gradient(0,y-8,0,innerBottom,[[0,'#fff8f2ee'],[.25,'#fff7efc2'],[.62,'#fff0e15c'],[1,'#ffffff00']]);c.fillStyle=veil;c.fillRect(-rx-2,y-8,2*(rx+2),Math.max(16,(innerBottom-y)*.58));
 this.oval(0,y+1,Math.max(10,rx-5),8,'#fff4edcf');
 }
 drink(t,s,mode,reduced){
  let c=this.c,kind=this.drinkKind(mode),tea=kind==='tea',bacxiu=kind==='bacxiu',sip=reduced?0:Math.max(0,1-Math.abs((s.elapsed-s.sipAt)-.55)/.55);c.translate(0,-sip*20);c.rotate(-sip*.085);this.hand(false);
  const {top,bottom,rim,foot}=this.glassSpec(kind),depth=bottom-top,innerBottom=bottom-11;
  const body=`M ${-rim} ${top} L ${-foot} ${bottom} Q 0 ${bottom+19} ${foot} ${bottom} L ${rim} ${top} Q 0 ${top-20} ${-rim} ${top} Z`;
  let glass=this.shape(body,this.gradient(-rim,0,rim,0,[[0,'#d2e7dc53'],[.12,'#d2e7dc12'],[.48,'#c7ded30a'],[.85,'#c7ded31a'],[1,'#d6e9dc55']]),'#b8c9c4a0',1.35);
  c.save();c.clip(glass);
  let y=innerBottom-(innerBottom-top-11)*s.amount,rx=foot+(rim-foot)*s.amount;
  const liquid=this.textures[tea?'teaLiquid':'coffeeLiquid'],base=this.textures[tea?'teaBase':'coffeeBase'],foam=this.textures.coffeeFoam;
  if(s.amount>0){
    let lp=new Path2D(`M ${-rx-2} ${y} Q 0 ${y-13} ${rx+2} ${y} L ${foot} ${innerBottom} Q 0 ${innerBottom+14} ${-foot} ${innerBottom} Z`);
    c.save();c.clip(lp);
    let fillGradient=tea
      ?this.gradient(-rim,0,rim,0,[[0,'#8c813b'],[.4,'#e5cc62'],[.7,'#f5dd80'],[1,'#968447']])
      :bacxiu
        ?this.gradient(-rim,y,rim,innerBottom,[[0,'#8c4f22'],[.22,'#bf7137'],[.52,'#d89d62'],[.76,'#f5ede6'],[1,'#fff7f1']])
        :this.gradient(-rim,0,rim,0,[[0,'#2c160d'],[.4,'#713014'],[.7,'#3f1909'],[1,'#27120a']]);
    c.fillStyle=fillGradient;c.fillRect(-rim,y-10,rim*2,innerBottom-y+25);
    if(liquid.complete&&liquid.naturalWidth){c.globalAlpha=tea?.93:(bacxiu?.82:.96);c.drawImage(liquid,-rx-2,y-4,(rx+2)*2,Math.max(12,innerBottom-y+15));c.globalAlpha=1}
    if(bacxiu){
      c.globalAlpha=.72;this.milkSwirls(y,innerBottom,rx,foot);c.globalAlpha=1;
      this.oval(0,y,rx,9,'#f6eee7');
      if(foam.complete&&foam.naturalWidth){let foamH=Math.min(28,Math.max(6,(innerBottom-y)*.26));c.globalAlpha=.88;c.drawImage(foam,-rx-1,y-7,2*rx+2,foamH+8);c.globalAlpha=1}
    }else{
      this.oval(0,y,rx,9,tea?'#d9c56eab':'#4b1f0c');
      if(!tea&&foam.complete&&foam.naturalWidth){let foamH=Math.min(24,Math.max(3,(innerBottom-y)*.22));c.globalAlpha=.96;c.drawImage(foam,-rx-1,y-6,2*rx+2,foamH+6);c.globalAlpha=1;this.oval(0,y,rx-2,8,'#c2a675a8');}
    }
    c.restore();
  }
  let melt=1-.52*s.elapsed/s.duration;
  for(let i=0;i<4;i++){
    let x=-40+i*26,iy=Math.min(innerBottom-5,y+(tea?2:10)+(i%2)*8),w=(tea?31:(bacxiu?27:23))*melt;
    c.save();c.translate(x+(reduced?0:Math.sin(t*.8+i)*1.3),iy);c.rotate(i*.24-.38+(reduced?0:sip*.09));
    let ig=this.gradient(-w/2,-w/2,w/2,w/2,[[0,tea?'#fbfff1be':(bacxiu?'#ffffffd8':'#bfa87c66')],[.35,tea?'#ebefdca0':(bacxiu?'#eef4f1bc':'#dcc49b4c')],[.75,tea?'#b0bfae64':(bacxiu?'#cadcd1aa':'#c19b5360')],[1,'#f0f5e280']]);
    this.shape(`M ${-w*.45} ${-w*.40} L ${w*.25} ${-w*.49} Q ${w*.5} ${-w*.38} ${w*.48} ${-w*.12} L ${w*.39} ${w*.39} Q 0 ${w*.5} ${-w*.42} ${w*.37} Z`,ig,'#f5f8df46',.65);this.rect(-w*.34,-w*.33,w*.58,2,1,'#fffce3a0');c.restore()
  }
  c.save();c.globalAlpha=.63;if(base.complete&&base.naturalWidth)c.drawImage(base,-foot,innerBottom,2*foot,bottom-innerBottom+13);c.restore();
  if(tea){for(let j=0;j<5;j++){let x=-rim+10+j*(rim*2-20)/4,xb=x*.75;this.shape(`M ${x} ${top+13} L ${xb} ${bottom-3} L ${xb+3} ${bottom-3} L ${x+5} ${top+13} Z`,'#f2f6d61c')}}
  this.shape(`M ${-rim+6} ${top+12} L ${-foot+6} ${bottom-8} L ${-foot+9} ${bottom-8} L ${-rim+10} ${top+12} Z`,'#f0f6e781');
  this.shape(`M ${rim-8} ${top+14} L ${foot-6} ${bottom-9} L ${foot-3} ${bottom-9} L ${rim-5} ${top+14} Z`,'#e5eee963');c.restore();
  this.oval(0,top,rim,13,'#c5d9d10c','#d6e4d8c0');this.oval(0,top+2,rim-4,10,'#ffffff00','#dbe9da65');this.oval(0,bottom,foot,10,'#cbded51d','#c7d7ce9c');
  for(let i=0;i<55;i++){let x=-rim+11+(i*29%(2*rim-22)),Y=top+19+(i*37%(depth-35))+(reduced?0:((s.elapsed*.30+i)%3));if(Math.abs(x)>rim-(rim-foot)*(Y-top)/depth-5)continue;let r=.6+(i%4)*.43;this.oval(x,Y,r,r*1.42,'#c4e0d025');this.oval(x-.35,Y-.65,r*.45,r*.55,'#f5fffa72')}
  this.hand(true);
 }
 draw(t,dt,s,mode,reduced){let c=this.c;c.clearRect(0,0,this.w,this.h);let scale=Math.min(this.w/390,this.h/630,1.5),cx=this.w*.48,cy=this.h*.70;const dock=document.getElementById('controls');let limit=dock.getBoundingClientRect().top-this.canvas.getBoundingClientRect().top;let kind=this.drinkKind(mode),tea=kind==='tea';if(this.h<480&&this.w>=550){scale=Math.min(this.h/420,this.w/750,1);cx=this.w*.72;cy=this.h*.62}else {scale=Math.min(scale,Math.max(.35,(limit-105)/275));cy=Math.min(cy,limit-110*scale-15);cy=Math.max(cy,150*scale+50)}let sway=reduced?0:Math.sin(t*.65)*1.2;let sip=reduced?0:Math.max(0,1-Math.abs((s.elapsed-s.sipAt)-.55)/.55);this.hit={cx:cx+sway,cy:cy-sip*20*scale,scale,angle:-sip*.085,tea};c.save();c.translate(cx+sway,cy);c.scale(scale,scale);this.drink(t,s,mode,reduced);c.restore()}
 hitGlass(clientX,clientY){if(!this.hit)return false;let r=this.canvas.getBoundingClientRect(),h=this.hit,dx=(clientX-r.left-h.cx)/h.scale,dy=(clientY-r.top-h.cy)/h.scale;let x=dx*Math.cos(h.angle)+dy*Math.sin(h.angle),y=-dx*Math.sin(h.angle)+dy*Math.cos(h.angle),top=h.tea?-122:-144,bottom=h.tea?88:91,rim=h.tea?73:66,foot=h.tea?56:51;return y>=top-13&&y<=bottom+11&&Math.abs(x)<=rim+(foot-rim)*Math.max(0,Math.min(1,(y-top)/(bottom-top)))+4}
}
