import {makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, waitFor} from '@motion-canvas/core';

const palette = {
  ink: '#14243A',
  muted: '#596B80',
  paper: '#F5F7FA',
  white: '#FFFFFF',
  line: '#D9E1EA',
  teal: '#007F78',
  tealPale: '#E6F5F2',
  gold: '#F0B94B',
  red: '#B74747',
  redPale: '#FFF0EE',
};

const beats = [
  {
    kicker: 'THE SOURCE',
    title: 'Start with a real rule',
    body: 'TRAVEL POLICY  ·  SECTION 4',
    quote: 'Submit expense claims within 30 days after the trip.',
    foot: 'Example handbook · Section 4',
    mode: 'document',
  },
  {
    kicker: 'THE QUESTION',
    title: 'Ask for what you need',
    body: 'How many days do I have to file an expense claim?',
    quote: 'Find the deadline rule, not every rule in the handbook.',
    foot: 'A specific question gives retrieval a target.',
    mode: 'question',
  },
  {
    kicker: 'RETRIEVAL',
    title: 'Search for relevant text',
    body: 'Expense claim deadline',
    quote: 'The system searches the indexed handbook for passages related to the question.',
    foot: 'Search finds candidates; it does not write the answer.',
    mode: 'search',
  },
  {
    kicker: 'SELECTED EVIDENCE',
    title: 'Keep the source visible',
    body: '“Submit expense claims within 30 days after the trip.”',
    quote: 'Travel Policy  ·  Section 4',
    foot: 'This passage directly answers the deadline question.',
    mode: 'evidence',
  },
  {
    kicker: 'MODEL CONTEXT',
    title: 'Pair question with evidence',
    body: 'QUESTION',
    quote: 'How many days do I have to file?',
    foot: 'SELECTED PASSAGE  ·  Travel Policy, Section 4',
    mode: 'context',
  },
  {
    kicker: 'GROUNDED ANSWER',
    title: 'Answer with a citation',
    body: 'File within 30 days after your trip.',
    quote: 'Source: Travel Policy  ·  Section 4',
    foot: 'The answer can be checked against the cited rule.',
    mode: 'answer',
  },
  {
    kicker: 'THE LIMIT',
    title: 'Retrieval can still miss',
    body: 'Missing or wrong evidence can mislead the model.',
    quote: 'RAG retrieves evidence. It does not guarantee truth.',
    foot: 'Check source quality, retrieval coverage, and the final answer.',
    mode: 'caveat',
  },
] as const;

export default makeScene2D(function* (view) {
  view.fill(palette.paper);

  const header = createRef<Txt>();
  const brand = createRef<Txt>();
  const panels = beats.map(() => createRef<Rect>());
  const kickers = beats.map(() => createRef<Txt>());
  const titles = beats.map(() => createRef<Txt>());
  const bodies = beats.map(() => createRef<Txt>());
  const quotes = beats.map(() => createRef<Txt>());
  const quoteCards = beats.map(() => createRef<Rect>());
  const footers = beats.map(() => createRef<Txt>());
  const progress = beats.map(() => createRef<Rect>());
  const page = beats.map(() => createRef<Txt>());

  view.add(
    <>
      <Txt ref={brand} text="AI NATION STUDIO   /   RAG IN PRACTICE" x={0} y={-790} fontSize={24} fontWeight={700} letterSpacing={2} fill={palette.teal} opacity={0} />
      <Txt ref={header} text="One question. One source." x={0} y={-690} fontSize={48} fontWeight={700} fill={palette.ink} opacity={0} />
      {beats.map((beat, index) => (
        <>
          <Rect
            ref={panels[index]}
            x={0}
            y={-5}
            width={900}
            height={1040}
            radius={28}
            fill={palette.white}
            stroke={palette.line}
            lineWidth={2}
            shadowColor={'#14243A18'}
            shadowBlur={24}
            shadowOffsetY={10}
            opacity={0}
          />
          <Txt ref={kickers[index]} text={beat.kicker} x={-370} y={-445} width={700} fontSize={25} fontWeight={700} letterSpacing={2} fill={palette.teal} textAlign="left" opacity={0} />
          <Txt ref={titles[index]} text={beat.title} x={0} y={-335} width={760} fontSize={47} fontWeight={700} fill={palette.ink} textWrap textAlign="left" opacity={0} />
          <Txt ref={bodies[index]} text={beat.body} x={0} y={-100} width={740} fontSize={beat.mode === 'question' || beat.mode === 'answer' ? 46 : 34} fontWeight={beat.mode === 'document' || beat.mode === 'evidence' ? 600 : 500} lineHeight={1.25} fill={palette.ink} textWrap textAlign="left" opacity={0} />
          <Rect
            ref={quoteCards[index]}
            x={0}
            y={150}
            width={740}
            height={beat.mode === 'document' || beat.mode === 'evidence' ? 250 : 220}
            radius={beat.mode === 'document' || beat.mode === 'evidence' ? 12 : 20}
            fill={beat.mode === 'caveat' ? palette.redPale : palette.tealPale}
            stroke={beat.mode === 'document' || beat.mode === 'evidence' ? palette.line : 'transparent'}
            lineWidth={2}
            opacity={0}
          />
          <Txt ref={quotes[index]} text={beat.quote} x={0} y={150} width={650} fontSize={beat.mode === 'context' ? 30 : 35} fontWeight={beat.mode === 'caveat' ? 600 : 500} lineHeight={1.25} fill={beat.mode === 'caveat' ? palette.red : palette.ink} textWrap textAlign="left" opacity={0} />
          <Txt ref={footers[index]} text={beat.foot} x={0} y={420} width={740} fontSize={25} lineHeight={1.2} fill={palette.muted} textWrap textAlign="left" opacity={0} />
          <Txt ref={page[index]} text={`${String(index + 1).padStart(2, '0')}  /  ${String(beats.length).padStart(2, '0')}`} x={0} y={650} fontSize={24} fontWeight={600} letterSpacing={2} fill={palette.muted} opacity={0} />
          <Rect ref={progress[index]} x={0} y={710} width={100 + index * 22} height={6} radius={3} fill={palette.gold} opacity={0} />
        </>
      ))}
      <Txt text="RAG retrieves evidence; people still verify the answer." x={0} y={800} width={940} fontSize={23} fontWeight={600} fill={palette.muted} textAlign="center" />
    </>,
  );

  yield* all(brand().opacity(1, 0.4), header().opacity(1, 0.4));
  yield* waitFor(0.3);

  for (let index = 0; index < beats.length; index++) {
    yield* all(
      panels[index]().opacity(1, 0.28),
      kickers[index]().opacity(1, 0.28),
      titles[index]().opacity(1, 0.28),
      bodies[index]().opacity(1, 0.28),
      quotes[index]().opacity(1, 0.28),
      quoteCards[index]().opacity(1, 0.28),
      footers[index]().opacity(1, 0.28),
      page[index]().opacity(1, 0.28),
      progress[index]().opacity(1, 0.28),
    );
    yield* waitFor(1.7);
    yield* all(
      panels[index]().opacity(0, 0.22),
      kickers[index]().opacity(0, 0.22),
      titles[index]().opacity(0, 0.22),
      bodies[index]().opacity(0, 0.22),
      quotes[index]().opacity(0, 0.22),
      quoteCards[index]().opacity(0, 0.22),
      footers[index]().opacity(0, 0.22),
      page[index]().opacity(0, 0.22),
      progress[index]().opacity(0, 0.22),
    );
  }

  yield* waitFor(0.4);
});
