var balance =  1000;

document.getElementById("balance").innerHTML = balance + " points";

function creditbtn (){

 var amount = Number(document.getElementById("amount").value)
    if (amount > 0 && amount <= balance) {
        balance = balance + amount;

        document.getElementById("balance").innerHTML = balance + " points";
        document.getElementById("amount").value = "";
        addHistory("🟢 CREDIT", amount);

        alert("✅ Credit successful!🪽");

    } else {
        alert(" ⚠️ Please enter a valid amount!🪽");
    }
}

function debitbtn(){
    var amount = Number(document.getElementById("amount").value)
  
    if (amount > 0 && amount <= balance) {

     balance = balance - amount;

     document.getElementById("balance").innerHTML = balance + " points";
     document.getElementById("amount").value = "";
     addHistory("🔴 DEBIT", amount);

     alert("✅ Debit successful!🪽");

    } else if (amount > balance) {

     alert("❌ Insufficient balance!");

    } else {
     alert("⚠️ Please enter a valid amount!🪽");
    }
    
}

document.getElementById("credit-btn").addEventListener("click", function () {
    creditbtn();
});

document.getElementById("debit-btn").addEventListener("click", function () {
    debitbtn();
});

var transactions = ["🟢 CREDIT - 500 points","🔴 DEBIT - 200 points","🟢 CREDIT - 300 points"];
transactions.push("🟢 CREDIT - 500 points");

function addHistory(type, amount) {

    var history = document.getElementById("history-list");

    var item = document.createElement("li");

    item.innerHTML = type + " : " + amount + " points";

    history.appendChild(item);
}