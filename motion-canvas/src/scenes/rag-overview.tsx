import {makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, waitFor} from '@motion-canvas/core';

const colors = {
  background: '#0B1220',
  panel: '#121E31',
  border: '#2B405C',
  text: '#F4F7FB',
  muted: '#A9B8CC',
  accent: '#48D7B2',
};

export default makeScene2D(function* (view) {
  view.fill(colors.background);
  const title = createRef<Txt>();
  const subtitle = createRef<Txt>();
  const steps = [
    {title: 'Retrieve', detail: 'Find relevant source passages'},
    {title: 'Ground', detail: 'Add evidence to the prompt'},
    {title: 'Answer', detail: 'Generate with citations'},
  ];
  const cards = steps.map(() => createRef<Rect>());
  const labels = steps.map(() => createRef<Txt>());
  const details = steps.map(() => createRef<Txt>());

  view.add(
    <>
      <Txt ref={title} text="RAG connects answers to evidence" x={0} y={-330} fontSize={58} fontWeight={700} fill={colors.text} opacity={0} />
      <Txt ref={subtitle} text="Retrieval-augmented generation · three clear steps" x={0} y={-260} fontSize={26} fill={colors.muted} opacity={0} />
      {steps.map((step, index) => {
        const x = (index - 1) * 560;
        return (
          <>
            <Rect ref={cards[index]} x={x} y={15} width={440} height={260} radius={28} fill={colors.panel} stroke={colors.border} lineWidth={3} opacity={0} />
            <Txt ref={labels[index]} text={step.title} x={x} y={-30} fontSize={42} fontWeight={700} fill={colors.accent} opacity={0} />
            <Txt ref={details[index]} text={step.detail} x={x} y={55} width={360} fontSize={25} textWrap fill={colors.text} opacity={0} />
          </>
        );
      })}
      <Txt text="Evidence in → grounded answer out" x={0} y={280} fontSize={30} fontWeight={600} fill={colors.text} opacity={0.9} />
    </>,
  );

  yield* all(title().opacity(1, 0.5), subtitle().opacity(1, 0.5));
  yield* waitFor(0.35);
  for (let index = 0; index < steps.length; index++) {
    yield* all(
      cards[index]().opacity(1, 0.35),
      labels[index]().opacity(1, 0.35),
      details[index]().opacity(1, 0.35),
    );
    if (index < steps.length - 1) yield* waitFor(0.2);
  }
  yield* waitFor(1.5);
});
