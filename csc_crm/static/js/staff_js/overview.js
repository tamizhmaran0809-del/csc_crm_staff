document.addEventListener("DOMContentLoaded", function () {

function animate(id,start,end,duration){

    let obj = document.getElementById(id);
    if(!obj) {
        console.log("Missing ID:", id);
        return;
    }

    let current = start;
    let step = Math.max(20, Math.floor(duration / (end - start)));

    let timer = setInterval(function(){

        current++;

        obj.innerHTML = current;

        if(current >= end){
            clearInterval(timer);
        }

    }, step);
}

/* TIME */
function updateTime(){
    let el = document.getElementById("over-liveTime");
    if(el){
        el.innerHTML = new Date().toLocaleTimeString();
    }
}

setInterval(updateTime, 1000);
updateTime();

});