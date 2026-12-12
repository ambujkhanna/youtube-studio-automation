import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';

const C = {
  bg: '#071321', panel: '#10243A', panel2: '#142D45', line: '#31516B',
  ink: '#F4F8FC', muted: '#A9BED0', cyan: '#51D6E8', blue: '#5597FF',
  lime: '#B8EF72', orange: '#FFB45E', red: '#F27B7B'
};

const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const fade = (f: number, a: number, b: number) => interpolate(f, [a,b], [0,1], clamp);
const windowOpacity = (f: number, start: number, end: number) => interpolate(f, [start,start+18,end-18,end], [0,1,1,0], clamp);
const rise = (f: number, at: number, distance = 70) => interpolate(f,[at,at+18],[distance,0],clamp);

const Text: React.FC<{children: React.ReactNode; size?: number; color?: string; weight?: number; style?: React.CSSProperties}> =
  ({children,size=34,color=C.ink,weight=600,style}) => <div style={{fontFamily:'Inter, Arial, sans-serif',fontSize:size,color,fontWeight:weight,lineHeight:1.18,...style}}>{children}</div>;

const Panel: React.FC<{x:number;y:number;w:number;h:number;children:React.ReactNode;stroke?:string;opacity?:number}> =
  ({x,y,w,h,children,stroke=C.line,opacity=1}) => <div style={{position:'absolute',left:x,top:y,width:w,height:h,boxSizing:'border-box',border:`2px solid ${stroke}`,borderRadius:26,background:C.panel,opacity,padding:24}}>{children}</div>;

const Dot: React.FC<{x:number;y:number;r?:number;color?:string;opacity?:number}> =
  ({x,y,r=7,color=C.cyan,opacity=1}) => <circle cx={x} cy={y} r={r} fill={color} opacity={opacity}/>;

const Header: React.FC<{stage:string;title:string;sub:string}> = ({stage,title,sub}) => (
  <>
    <Text size={23} color={C.cyan} weight={700} style={{letterSpacing:4}}>{stage}</Text>
    <Text size={53} weight={750} style={{marginTop:18,maxWidth:900}}>{title}</Text>
    <Text size={27} color={C.muted} weight={450} style={{marginTop:16,maxWidth:900}}>{sub}</Text>
  </>
);

export const RagRetrieval: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s1 = windowOpacity(f,0,72), s2 = windowOpacity(f,72,168), s3 = windowOpacity(f,168,276), s4 = windowOpacity(f,276,378), s5 = windowOpacity(f,378,480);
  const section = f < 72 ? 0 : f < 168 ? 1 : f < 276 ? 2 : f < 378 ? 3 : 4;
  const pulse = 0.55 + 0.45*Math.sin(f/5);
  const queryX = interpolate(f,[168,220,260],[210,520,820],clamp);
  const selected = f >= 276;
  const chunks = [
    {y:610,label:'Chunk 01 · deployment guide',match:true},
    {y:760,label:'Chunk 02 · pricing appendix',match:false},
    {y:910,label:'Chunk 03 · retrieval design',match:true},
    {y:1060,label:'Chunk 04 · unrelated notes',match:false}
  ];

  return <AbsoluteFill style={{background:C.bg,color:C.ink,overflow:'hidden'}}>
    <div style={{position:'absolute',inset:0,opacity:.16,backgroundImage:'linear-gradient(#28435a 1px, transparent 1px),linear-gradient(90deg,#28435a 1px, transparent 1px)',backgroundSize:'72px 72px'}}/>
    <div style={{position:'absolute',left:64,top:74,right:64}}>
      <Text size={23} color={C.muted} weight={700} style={{letterSpacing:5}}>AI NATION STUDIO  /  RAG SYSTEMS</Text>
      <div style={{height:3,background:C.line,marginTop:24}}><div style={{height:3,width:`${(f/480)*100}%`,background:C.cyan}}/></div>
    </div>

    <div style={{position:'absolute',left:64,top:180,opacity:1-section*.0}}>
      <Header stage={['01  /  USER QUESTION','02  /  EMBEDDING','03  /  VECTOR SEARCH','04  /  RELEVANT CONTEXT','05  /  GROUNDED ANSWER'][section]}
        title={['A question enters the system','Turn meaning into numbers','Search for similar meaning','Keep only useful evidence','Give the model grounded context'][section]}
        sub={['The user asks about information stored in external documents.','The same embedding model represents the query in vector space.','The retriever compares the query vector with indexed document vectors.','Relevant passages are selected; unrelated results are discarded.','The selected passages are supplied alongside the original question.'][section]}/>
    </div>

    {/* Scene 1: question as a real search interaction */}
    <div style={{position:'absolute',left:70,top:610,width:940,opacity:s1,transform:`translateY(${rise(f,0)}px)`}}>
      <Panel x={0} y={0} w={940} h={300} stroke={C.blue}>
        <Text size={23} color={C.muted}>USER QUERY</Text>
        <Text size={43} style={{marginTop:28}}>“How does vector retrieval find the best passages?”</Text>
        <div style={{display:'flex',gap:14,marginTop:38,alignItems:'center'}}>
          <div style={{width:18,height:18,borderRadius:20,background:C.lime}}/>
          <Text size={24} color={C.muted}>Question received</Text>
        </div>
      </Panel>
    </div>

    {/* Scene 2: query transforms into a vector */}
    <div style={{position:'absolute',left:70,top:590,opacity:s2}}>
      <Panel x={0} y={0} w={940} h={340} stroke={C.cyan}>
        <Text size={25} color={C.cyan}>EMBEDDING MODEL</Text>
        <Text size={36} style={{marginTop:20}}>Question meaning → numerical vector</Text>
        <div style={{display:'flex',gap:12,marginTop:42,alignItems:'center'}}>
          {[0.12,0.84,-0.31,0.57,0.09,-0.66,0.42,0.73].map((v,i)=><div key={i} style={{width:86,height:116,borderRadius:14,background:C.panel2,border:`2px solid ${C.line}`,display:'flex',alignItems:'center',justifyContent:'center'}}><Text size={25} color={i%2?C.cyan:C.lime}>{v.toFixed(2)}</Text></div>)}
        </div>
        <Text size={23} color={C.muted} style={{marginTop:24}}>One vector captures semantic features of the query.</Text>
      </Panel>
      <svg width="940" height="220" style={{marginTop:20}}><path d="M470 0 V150" stroke={C.cyan} strokeWidth="5" strokeDasharray="12 12" fill="none"/><path d="M450 130 L470 155 L490 130" stroke={C.cyan} strokeWidth="5" fill="none"/></svg>
    </div>

    {/* Scene 3: vector travels into index; documents respond */}
    <div style={{position:'absolute',left:70,top:560,opacity:s3}}>
      <Text size={26} color={C.cyan}>VECTOR INDEX  /  SIMILARITY SEARCH</Text>
      <div style={{position:'relative',width:940,height:820,marginTop:24,borderRadius:30,background:C.panel,border:`2px solid ${C.line}`,overflow:'hidden'}}>
        <svg width="940" height="820" style={{position:'absolute',inset:0}}>
          {Array.from({length:11},(_,i)=>Array.from({length:7},(_,j)=><Dot key={i+'-'+j} x={100+i*74} y={100+j*95} r={4} color={C.line}/>))}
          <path d="M120 410 C300 410 360 240 500 240 S700 390 830 390" stroke={C.cyan} strokeWidth="4" strokeDasharray="10 12" fill="none" opacity=".8"/>
          <circle cx={queryX-70} cy={410} r={17} fill={C.lime} opacity={pulse}/>
          {chunks.map((c,i)=><g key={i}><rect x="115" y={c.y-550} width="710" height="104" rx="18" fill={c.match?C.panel2:'#0B1A29'} stroke={c.match?C.cyan:C.line} strokeWidth="3" opacity={f>210?(c.match?1:.35):.55}/><text x="150" y={c.y-486} fill={c.match?C.ink:C.muted} fontSize="27" fontFamily="Arial">{c.label}</text>{f>225&&c.match&&<path d={`M760 ${c.y-520} l18 18 l34 -38`} stroke={C.lime} strokeWidth="7" fill="none"/>}</g>)}
        </svg>
        <div style={{position:'absolute',left:44,top:28}}><Text size={23} color={C.muted}>DOCUMENT VECTORS</Text></div>
        <div style={{position:'absolute',left:44,bottom:30}}><Text size={23} color={C.cyan}>Query vector compares against indexed vectors</Text></div>
      </div>
    </div>

    {/* Scene 4: select matching chunks and move them into context */}
    <div style={{position:'absolute',left:70,top:590,opacity:s4}}>
      <Text size={25} color={C.cyan}>TOP-K RETRIEVAL  /  FILTERED RESULTS</Text>
      {chunks.map((c,i)=><div key={i} style={{position:'absolute',left:0,top:80+i*150,width:940,height:112,borderRadius:20,background:c.match?C.panel2:'#0B1A29',border:`2px solid ${c.match?C.cyan:C.line}`,opacity:c.match?1:.28,display:'flex',alignItems:'center',padding:'0 28px',boxSizing:'border-box',transform:`translateX(${c.match?interpolate(f,[276,330],[0,60],clamp):0}px)`}}>
        <div style={{width:22,height:22,borderRadius:30,background:c.match?C.lime:C.line,marginRight:22}}/>
        <Text size={29}>{c.label}</Text>
        <div style={{marginLeft:'auto'}}><Text size={22} color={c.match?C.lime:C.muted}>{c.match?'SELECTED':'LOW RELEVANCE'}</Text></div>
      </div>)}
      <div style={{position:'absolute',left:0,top:720,width:940,height:170,borderRadius:24,border:`2px solid ${C.lime}`,background:'#132A2B',padding:26,boxSizing:'border-box',opacity:fade(f,330,350)}}>
        <Text size={23} color={C.lime}>CONTEXT WINDOW</Text>
        <Text size={28} style={{marginTop:14}}>Only the relevant passages move forward.</Text>
      </div>
    </div>

    {/* Scene 5: question + evidence become model context */}
    <div style={{position:'absolute',left:70,top:600,opacity:s5}}>
      <Panel x={0} y={0} w={940} h={180} stroke={C.blue}>
        <Text size={23} color={C.blue}>ORIGINAL QUESTION</Text>
        <Text size={31} style={{marginTop:16}}>How does vector retrieval find the best passages?</Text>
      </Panel>
      <div style={{height:40,marginLeft:465,borderLeft:`4px dashed ${C.cyan}`}}/>
      <Panel x={0} y={220} w={940} h={220} stroke={C.lime}>
        <Text size={23} color={C.lime}>RETRIEVED CONTEXT</Text>
        <Text size={30} style={{marginTop:16}}>Deployment guide  ·  Retrieval design</Text>
        <Text size={23} color={C.muted} style={{marginTop:12}}>Selected evidence is attached to the prompt.</Text>
      </Panel>
      <div style={{height:40,marginLeft:465,borderLeft:`4px dashed ${C.cyan}`}}/>
      <div style={{width:940,height:170,borderRadius:26,background:'#17354A',border:`2px solid ${C.cyan}`,padding:28,boxSizing:'border-box'}}>
        <Text size={25} color={C.cyan}>LANGUAGE MODEL INPUT</Text>
        <Text size={34} style={{marginTop:16}}>Question + retrieved evidence → grounded answer</Text>
      </div>
    </div>

    <div style={{position:'absolute',left:64,right:64,bottom:82,display:'flex',justifyContent:'space-between',alignItems:'center'}}>
      <Text size={21} color={C.muted}>RAG · ONLINE RETRIEVAL</Text>
      <Text size={21} color={C.muted}>{String(Math.floor(f/fps)).padStart(2,'0')}s  /  20s</Text>
    </div>
  </AbsoluteFill>;
};
