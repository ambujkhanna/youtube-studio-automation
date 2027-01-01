import React from "react";
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from "remotion";

type Board = {type?: string; stage?: string; text?: string; cue?: string; hold?: boolean};
type EpisodeLine = {who?: string; text?: string; board?: Board};
type Episode = {title?: string; lines: EpisodeLine[]};
type TimedWord = [string, number, number] | {word?: string; text?: string; start?: number; end?: number};
type TimingLine = {speaker?: string; text?: string; start: number; end: number; words?: TimedWord[]};
type Timing = {duration: number; lines: TimingLine[]};

export type RagEvidenceProps = {
  episode: Episode;
  timing: Timing;
};

const palette: Record<string, {accent: string; kicker: string; headline: string}> = {
  document: {accent: "#5CB8FF", kicker: "01 / SOURCE", headline: "Start with a source"},
  question: {accent: "#B69CFF", kicker: "02 / QUESTION", headline: "Ask a clear question"},
  search: {accent: "#50D6B0", kicker: "03 / RETRIEVAL", headline: "Find relevant evidence"},
  evidence: {accent: "#FFC56B", kicker: "04 / EVIDENCE", headline: "Select the right passage"},
  context: {accent: "#69C5FF", kicker: "05 / CONTEXT", headline: "Give the model its context"},
  answer: {accent: "#8FE39A", kicker: "06 / GROUNDED ANSWER", headline: "Answer with a source"},
  caveat: {accent: "#FF8C8C", kicker: "07 / LIMITATION", headline: "Retrieval is not a guarantee"},
};

const normalizeWord = (word: TimedWord) => {
  if (Array.isArray(word)) return {text: String(word[0] || ""), start: Number(word[1] || 0), end: Number(word[2] || 0)};
  return {text: String(word.text || word.word || ""), start: Number(word.start || 0), end: Number(word.end || 0)};
};

const cueTime = (board: Board, line: TimingLine) => {
  const cue = String(board.cue || "").toLowerCase();
  if (!cue) return line.start;
  const found = (line.words || []).map(normalizeWord).find((w) => w.text.toLowerCase().replace(/^[^a-z0-9]+|[^a-z0-9]+$/g, "").startsWith(cue));
  return found ? found.start : line.start;
};

const rounded = (radius: number): React.CSSProperties => ({borderRadius: radius});

const DocumentArt: React.FC<{accent: string}> = ({accent}) => (
  <div style={{width: 390, height: 470, background: "linear-gradient(145deg,#FFFFFF,#E8F0FA)", borderRadius: 26, padding: 38, boxShadow: "0 30px 70px #0006", transform: "rotate(-3deg)", color: "#17243B"}}>
    <div style={{fontSize: 18, letterSpacing: 4, color: accent, fontWeight: 900}}>COMPANY HANDBOOK</div>
    <div style={{fontSize: 38, fontWeight: 900, marginTop: 26}}>Travel policy</div>
    <div style={{height: 2, background: "#D5DFEB", margin: "22px 0"}}/>
    {["Expenses and reimbursement","Section 4 · Claim deadlines","Submit claims after your trip","Keep receipts and references"].map((v,i)=><div key={i} style={{fontSize: i===1?21:17, fontWeight:i===1?800:500, margin:"22px 0", color:i===1?"#243D63":"#66758B"}}>{v}</div>)}
    <div style={{marginTop:36, display:"inline-block", background:accent+"22", color:"#24476D", padding:"12px 20px", borderRadius:14, fontWeight:800}}>SOURCE DOCUMENT</div>
  </div>
);

const QuestionArt: React.FC<{text: string; accent: string}> = ({text,accent}) => (
  <div style={{width:660, background:"linear-gradient(145deg,#FFFFFF,#F1EDFF)", borderRadius:36, padding:"48px 54px", color:"#17243B", boxShadow:"0 30px 70px #0006", position:"relative"}}>
    <div style={{fontSize:18,letterSpacing:4,color:accent,fontWeight:900}}>VIEWER QUESTION</div>
    <div style={{fontSize:48,lineHeight:1.18,fontWeight:900,marginTop:28}}>{text || "How many days do I have to file an expense claim?"}</div>
    <div style={{position:"absolute",bottom:-24,left:90,width:48,height:48,background:"#F1EDFF",transform:"rotate(45deg)"}}/>
  </div>
);

const SearchArt: React.FC<{accent: string}> = ({accent}) => (
  <div style={{width:700}}>
    <div style={{background:"#F7FAFF",borderRadius:24,padding:"22px 30px",display:"flex",alignItems:"center",gap:20,color:"#1C2B45",fontSize:28,fontWeight:700,boxShadow:"0 24px 60px #0005"}}>
      <span style={{color:accent,fontSize:38}}>⌕</span><span>expense claim deadline</span><span style={{marginLeft:"auto",fontSize:16,color:"#72829B"}}>SEARCH QUERY</span>
    </div>
    <div style={{display:"flex",gap:18,marginTop:28}}>
      {["Travel policy","Meal allowance","Booking guide"].map((x,i)=><div key={x} style={{flex:1,background:i===0?"#1B3557":"#172943",border:"1px solid "+(i===0?accent:"#40516B"),borderRadius:18,padding:22,color:"#EAF2FF",fontSize:21,fontWeight:800,opacity:i===0?1:.55,transform:i===0?"translateY(-8px)":"none"}}><div style={{fontSize:13,color:accent,letterSpacing:2}}>INDEX {i+1}</div><div style={{marginTop:18}}>{x}</div><div style={{marginTop:12,fontSize:15,color:"#9DB0C9"}}>{i===0?"Relevant match":"Lower relevance"}</div></div>)}
    </div>
  </div>
);

const EvidenceArt: React.FC<{accent: string; text: string}> = ({accent,text}) => (
  <div style={{width:760,background:"#F7FAFF",borderRadius:28,padding:38,color:"#1A2B44",boxShadow:"0 30px 70px #0006"}}>
    <div style={{fontSize:16,color:accent,fontWeight:900,letterSpacing:3}}>TRAVEL POLICY · SECTION 4</div>
    <div style={{fontSize:31,lineHeight:1.45,fontWeight:700,marginTop:28}}>
      Submit expense claims <span style={{background:"#FFE28A",padding:"2px 8px",borderRadius:8,color:"#3A2B08"}}>within 30 days</span> after the trip.
    </div>
    <div style={{marginTop:30,borderTop:"1px solid #D8E1ED",paddingTop:20,fontSize:16,color:"#65758B"}}>{text || "Selected passage · source evidence"}</div>
  </div>
);

const ContextArt: React.FC<{accent: string; text: string}> = ({accent,text}) => {
  const [question, passage] = (text || "").replace("QUESTION: ","").split(" / PASSAGE: ");
  return <div style={{display:"flex",alignItems:"center",gap:20,width:850}}>
    <div style={{flex:1,background:"#F4F0FF",borderRadius:22,padding:26,color:"#26304A",minHeight:230}}>
      <div style={{fontSize:15,fontWeight:900,letterSpacing:2,color:"#8D75DB"}}>QUESTION</div>
      <div style={{fontSize:24,fontWeight:800,marginTop:22,lineHeight:1.3}}>{question || "How many days to file?"}</div>
    </div>
    <div style={{fontSize:40,color:accent,fontWeight:900}}>+</div>
    <div style={{flex:1,background:"#EAF6FF",borderRadius:22,padding:26,color:"#26304A",minHeight:230}}>
      <div style={{fontSize:15,fontWeight:900,letterSpacing:2,color:"#368BBE"}}>RETRIEVED PASSAGE</div>
      <div style={{fontSize:22,fontWeight:700,marginTop:22,lineHeight:1.35}}>{passage || "Submit expense claims within 30 days after the trip."}</div>
    </div>
    <div style={{fontSize:34,color:accent}}>→</div>
    <div style={{background:"#1E395D",border:"2px solid "+accent,borderRadius:22,padding:24,color:"#FFFFFF",fontSize:22,fontWeight:900}}>MODEL<br/>CONTEXT</div>
  </div>;
};

const AnswerArt: React.FC<{accent: string; text: string}> = ({accent,text}) => (
  <div style={{width:700,background:"linear-gradient(145deg,#F6FFF7,#E2F7E7)",borderRadius:30,padding:42,color:"#163A28",boxShadow:"0 30px 70px #0006"}}>
    <div style={{fontSize:16,letterSpacing:3,fontWeight:900,color:"#3C9D62"}}>GROUNDED ANSWER</div>
    <div style={{fontSize:52,lineHeight:1.12,fontWeight:900,marginTop:28}}>{text || "File within 30 days after your trip."}</div>
    <div style={{marginTop:34,display:"inline-flex",alignItems:"center",gap:14,background:"#D0EED8",borderRadius:14,padding:"14px 18px",fontSize:18,fontWeight:800}}>↗ Travel Policy · Section 4</div>
  </div>
);

const CaveatArt: React.FC<{accent: string; text: string}> = ({accent,text}) => (
  <div style={{width:700,background:"linear-gradient(145deg,#FFF7F7,#FCE5E5)",borderRadius:30,padding:42,color:"#51252A",boxShadow:"0 30px 70px #0006"}}>
    <div style={{fontSize:68,color:"#D94B58"}}>⚠</div>
    <div style={{fontSize:42,fontWeight:900,lineHeight:1.15,marginTop:12}}>{text || "Missing or wrong evidence can mislead."}</div>
    <div style={{fontSize:20,color:"#92515A",marginTop:24}}>RAG retrieves evidence. It does not guarantee truth.</div>
  </div>
);

const Art: React.FC<{stage: string; text: string; accent: string}> = ({stage,text,accent}) => {
  if (stage==="document") return <DocumentArt accent={accent}/>;
  if (stage==="question") return <QuestionArt text={text} accent={accent}/>;
  if (stage==="search") return <SearchArt accent={accent}/>;
  if (stage==="evidence") return <EvidenceArt text={text} accent={accent}/>;
  if (stage==="context") return <ContextArt text={text} accent={accent}/>;
  if (stage==="answer") return <AnswerArt text={text} accent={accent}/>;
  if (stage==="caveat") return <CaveatArt text={text} accent={accent}/>;
  return <DocumentArt accent={accent}/>;
};

export const RagEvidence: React.FC<RagEvidenceProps> = ({episode,timing}) => {
  const frame=useCurrentFrame();
  const {fps,durationInFrames}=useVideoConfig();
  const seconds=frame/fps;
  const lines=timing.lines || [];
  const currentIndex=lines.findIndex((line)=>seconds>=line.start && seconds<line.end);
  const currentLine=currentIndex>=0?lines[currentIndex]:null;
  const boardEvents=episode.lines.map((line,index)=>{
    const board=line.board;
    if (!board || board.type!=="case_study" || board.hold) return null;
    const timed=lines[index];
    if (!timed) return null;
    return {index,board,at:cueTime(board,timed)};
  }).filter((x): x is {index:number;board:Board;at:number}=>Boolean(x));
  const visibleEvents=boardEvents.filter((event)=>seconds>=event.at);
  const active=visibleEvents.length?visibleEvents[visibleEvents.length-1]:null;
  const stage=active?.board.stage || "document";
  const text=active?.board.text || episode.title || "RAG in practice";
  const style=palette[stage] || palette.document;
  const intro=spring({frame, fps, config:{damping:18,stiffness:100}});
  const stageFrame=active?Math.max(0,frame-active.at*fps):frame;
  const stageProgress=spring({frame:stageFrame,fps,config:{damping:16,stiffness:115}});
  const stageOpacity=interpolate(stageProgress,[0,1],[0,1],{extrapolateRight:"clamp"});
  const fade=interpolate(frame,[0,18],[0,1],{extrapolateRight:"clamp"});
  const wordList=(currentLine?.words || []).map(normalizeWord);
  const wordIndex=wordList.findIndex((w)=>seconds>=w.start && seconds<w.end);
  const chunkStart=wordIndex<0?0:Math.floor(wordIndex/4)*4;
  const chunk=wordList.slice(chunkStart,chunkStart+4);
  const activeWord=wordIndex<0?-1:wordIndex-chunkStart;
  const caption=chunk.length?chunk.map((w,i)=>({text:w.text,active:i===activeWord})):[];

  return <AbsoluteFill style={{background:"radial-gradient(ellipse at 50% 45%,#233D60 0%,#12233B 55%,#0A1424 100%)",color:"#F4F8FF",fontFamily:"Arial, sans-serif",opacity:fade}}>
    <Audio src={staticFile("mix.wav")} volume={1}/>
    <AbsoluteFill style={{opacity:.16,backgroundImage:"linear-gradient(#7EA3C422 1px, transparent 1px),linear-gradient(90deg,#7EA3C422 1px, transparent 1px)",backgroundSize:"56px 56px"}}/>
    <div style={{position:"absolute",top:46,left:84,right:84,display:"flex",justifyContent:"space-between",alignItems:"center"}}>
      <div style={{fontSize:18,letterSpacing:5,fontWeight:900,color:"#9CB8D8"}}>AI NATION STUDIO <span style={{color:"#F0B45C"}}>·</span> RAG IN PRACTICE</div>
      <div style={{fontSize:15,letterSpacing:3,color:style.accent,fontWeight:900}}>{style.kicker}</div>
    </div>
    <div style={{position:"absolute",left:84,top:150,width:610}}>
      <div style={{fontSize:17,letterSpacing:4,color:style.accent,fontWeight:900}}>ONE QUESTION · ONE SOURCE · ONE ANSWER</div>
      <div style={{fontSize:58,lineHeight:1.05,fontWeight:900,marginTop:22,maxWidth:590}}>{style.headline}</div>
      <div style={{height:5,width:160,background:style.accent,borderRadius:5,marginTop:28,transformOrigin:"left",transform:`scaleX(${interpolate(frame,[0,24],[0,1],{extrapolateRight:"clamp"})})`}}/>
      <div style={{fontSize:21,lineHeight:1.5,color:"#AFC2D9",marginTop:30,maxWidth:560}}>Retrieval-augmented generation connects a model's answer to selected source evidence.</div>
      <div style={{marginTop:50,display:"flex",gap:10}}>
        {Object.keys(palette).map((key,i)=><div key={key} style={{height:7,flex:1,borderRadius:7,background:boardEvents.some((event)=>event.board.stage===key&&seconds>=event.at)?palette[key].accent:"#40546E"}}/>)}
      </div>
    </div>
    <div style={{position:"absolute",left:760,top:150,width:1080,height:700,display:"flex",alignItems:"center",justifyContent:"center",transform:`translateY(${interpolate(stageProgress,[0,1],[58,0])}px) scale(${interpolate(stageProgress,[0,1],[.90,1])})`,opacity:stageOpacity}}>
      <div style={{position:"absolute",width:900,height:620,borderRadius:60,border:"1px solid #6E8FB533",background:"linear-gradient(145deg,#FFFFFF0A,#FFFFFF02)",boxShadow:"0 40px 120px #0005"}}/>
      <div style={{position:"relative"}}>
        <Art stage={stage} text={text} accent={style.accent}/>
      </div>
    </div>
    <div style={{position:"absolute",bottom:58,left:120,right:120,minHeight:96,display:"flex",alignItems:"center",justifyContent:"center"}}>
      <div style={{maxWidth:1500,background:"#071426D9",border:"1px solid #6C8AAA66",borderRadius:22,padding:"22px 36px",fontSize:34,fontWeight:800,letterSpacing:.3,textAlign:"center",boxShadow:"0 16px 50px #0006"}}>
        {caption.map((w,i)=><span key={i} style={{color:w.active?"#FFD46B":"#FFFFFF",textShadow:w.active?"0 0 22px #FFB64A66":"none",marginRight:12}}>{w.text}</span>)}
      </div>
    </div>
    <div style={{position:"absolute",bottom:22,left:84,fontSize:13,color:"#7189A6",letterSpacing:2}}>EVIDENCE-LED EXPLAINER · EXPERIMENTAL REMOTION RENDER</div>
    <div style={{position:"absolute",bottom:22,right:84,fontSize:13,color:"#7189A6"}}>{Math.floor(seconds)}s / {Math.ceil(timing.duration)}s</div>
  </AbsoluteFill>;
};
