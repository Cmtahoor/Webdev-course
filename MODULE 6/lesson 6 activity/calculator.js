function gethistory(){
    var t= document.getElementById("history-value").innerText;
    return t;
}
function printhistory(num){
  document.getElementById("history-value").innerText = num
}
function getoutput() {
    var p = document.getElementById("output-value").innerText;
    return p;
}
function printoutput(num) {
    if( num ==  ""){
        document.getElementById("output-value").innerText = num;
    }
    else{
        document.getElementById("output-value").innerText = getformatted(num)
    }
}
function getformatted(num){
    var n = Number(num);
    var value = n.toLocaleString("en");
    return value; 

}
function reverseNumberFormat(num){
   return Number(num.replace(/,/g, "" ))
}

var operator = document.getElementsByClassName("operator")
for(var i=0;i<operator.length;i=i+1 ){
    operator[i].addEventListener("click",function(){
        if (this.id==clear){
            printhistory("")
            printoutput("")
        }
        else if (this.id=="backspace"){
            var output = (reverseNumberFormat(getoutput())).toString()
            if(output){
               output = output.substring(0,output.length-1)
                printoutput(output)
            }
        }
        else{
            var output=getoutput();
            var history=gethistory();
            if(output=="" & history!=""){
                if(NaN(history[history.length-1])){
                    history = history.substr(0,history.length-1)
                }
            }
            if(output!="" || history!="" ){
                if(output==""){
                    output=""
                }
                else{
                    output=reverseNumberFormat(output)
                }
                history=history+output
                if(this.id=="="){
                    var result = eval(history);
                    printhistory("");
                    printoutput(result);
                }
                else{
                    history = history+this.id
                    printhistory(history);
                    printoutput("");
                }
            }
            
        }
    })
}

var number = document.getElementsByClassName("number");

for (var i = 0; i < number.length; i++) {
    number[i].addEventListener('click', function () {
        var

        output = reverseNumberFormat(getOutput()); if (output != NaN) { // If output is a number output=output + this.id;

            printoutput(output);

        }
    });

}



