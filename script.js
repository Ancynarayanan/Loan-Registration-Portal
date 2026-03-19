
document.addEventListener("DOMContentLoaded", () => {
  const num = id => Number(document.getElementById(id)?.value) || 0;
  const set = (id,val) => { const el=document.getElementById(id); if(el) el.value=Math.abs(Number(val)).toFixed(2); };

  function calcAmount() {
    const total = num("regFees")+num("oaFees")+num("print_fee")+num("officePrint")+num("otherExpense");
    set("totalAmount", total);
    set("todayExpense", total);
    set("finalTotal", num("Fees_Amount2") - total);
    set("todayBalance", num("finalTotal"));
    calcBalance();
  }
  ["print_fee","otherExpense"].forEach(id => document.getElementById(id)?.addEventListener("input",calcAmount));
  document.getElementById("Fees_Amount1")?.addEventListener("input",function(){
    document.getElementById("Fees_Amount2").value=this.value; calcAmount();
  });

  function calcBalance() {
    const balance = num("oldBalance")+num("todayBalance");
    set("balance",balance);
    set("todayOffice",balance);
    set("officeTotal",balance);
  }
  ["oldBalance","todayBalance"].forEach(id=>document.getElementById(id)?.addEventListener("input",calcBalance));

  function calcEPayment(){
    set("totalEPayment",num("stamp")+num("fees")+num("com")+num("cd")+num("dw")+num("flag"));
  }
  document.getElementById("loanAmount")?.addEventListener("input",()=>{
    const loan=num("loanAmount");
    set("stamp",loan*0.005);
    set("fees",loan>=800000?8000:loan*0.01);
    calcEPayment();
  });
  document.getElementById("flag")?.addEventListener("input",calcEPayment);

  const oldBalanceInput=document.getElementById("oldBalance");
  const oldBalanceReason=document.getElementById("oldBalanceReason");
  if(oldBalanceInput&&oldBalanceReason){
    oldBalanceInput.addEventListener("focus",()=>{ oldBalanceReason.style.display="block"; });
    oldBalanceInput.addEventListener("blur",()=>{ if(!oldBalanceInput.value){ oldBalanceReason.style.display="none"; } });
  }

  calcAmount();
});