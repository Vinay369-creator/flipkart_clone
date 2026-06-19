optag=document.getElementById('otpval')

optag.addEventListener('input',key)
function key(){
console.log(optag.value)
    if (optag.value.length===4){
        document.getElementById('register').disabled=false
        
    }
}
