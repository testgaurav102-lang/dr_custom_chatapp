
import React,{useState, useEffect} from "react";
import ReactDOM from "react-dom/client";

function App(){
 const [messages,setMessages]=useState([
   {role:"assistant",content:"Hello! Ask me anything."}
 ]);
 const [input,setInput]=useState("");
 const [sessionId,setSessionId]=useState(null);

 useEffect(() => {
   // Generate a unique session ID on first load
   const id = "session_" + Date.now() + "_" + Math.random().toString(36).substr(2, 9);
   setSessionId(id);
 }, []);

 async function send(){
   if(!input || !sessionId) return;

   const userMsg={role:"user",content:input};
   setMessages(m=>[...m,userMsg]);

   try{
     const res=await fetch("/api/v1/chat",{
       method:"POST",
       headers:{"Content-Type":"application/json"},
       body:JSON.stringify({
         session_id:sessionId,
         message:input
       })
     });
     
     if(!res.ok){
       const errorText = await res.text();
       throw new Error(`HTTP ${res.status}: ${errorText}`);
     }
     
     const data=await res.json();

     setMessages(m=>[
       ...m,
       {role:"assistant",content:data.answer || "No response received."}
     ]);
   }catch(e){
     console.error("Error:",e);
     setMessages(m=>[
       ...m,
       {role:"assistant",content:"Backend connection error: "+e.message}
     ]);
   }

   setInput("");
 }

 return (
  <div style={{height:"100vh",display:"flex",flexDirection:"column",fontFamily:"Arial"}}>
    <div style={{padding:16,borderBottom:"1px solid #ddd"}}>
      <h2>LLM Chat Assistant</h2>
      {sessionId && <p style={{fontSize:"12px",color:"#666"}}>Session: {sessionId}</p>}
    </div>

    <div style={{flex:1,overflow:"auto",padding:20}}>
      {messages.map((m,i)=>
        <div key={i} style={{marginBottom:12}}>
          <b>{m.role==="user"?"You":"Assistant"}:</b> {m.content}
        </div>
      )}
    </div>

    <div style={{padding:16,borderTop:"1px solid #ddd"}}>
      <div style={{display:"flex",gap:8,marginTop:8}}>
        <input
          style={{flex:1}}
          value={input}
          onChange={e=>setInput(e.target.value)}
          onKeyPress={e => e.key === 'Enter' && send()}
          placeholder="Ask anything..."
        />
        <button onClick={send}>Send</button>
      </div>
    </div>
  </div>
 )
}

ReactDOM.createRoot(document.getElementById("root")).render(<App/>);
