// Time and liquid are independent: manual sips do not shorten the break.
class BreakSession {
 constructor(duration=CONFIG.session.duration,sips=CONFIG.drink.sips){this.duration=duration;this.sips=sips;this.reset()}
 reset(){this.elapsed=0;this.amount=1;this.sipped=0;this.refillAt=0;this.manualSips=0;this.done=false;this.sipAt=-99}
 updateAmount(){this.amount=Math.max(0,Math.round((1-(this.sipped-this.refillAt)/this.sips-this.manualSips*CONFIG.drink.manualSip)*1e6)/1e6)}
 refill(){if(this.done)return false;this.refillAt=this.sipped;this.manualSips=0;this.updateAmount();return true}
 sip(){if(this.done||this.amount<=0)return false;this.manualSips++;this.updateAmount();this.sipAt=this.elapsed;return true}
 advance(dt){const events=[];if(this.done||!Number.isFinite(dt)||dt<=0)return events;this.elapsed=Math.min(this.duration,this.elapsed+dt);const n=Math.min(this.sips,Math.floor(this.elapsed/this.duration*this.sips+1e-9));if(n>this.sipped){if(this.amount>0){this.sipAt=this.elapsed;events.push('sip')}this.sipped=n;this.updateAmount()}if(this.elapsed>=this.duration){this.done=true;events.push('end')}return events}
}
