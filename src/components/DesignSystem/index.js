import React from 'react';
import Link from '@docusaurus/Link';
import styles from './styles.module.css';

/* ---------- Page header ---------- */

export function ComponentHero({ summary, meta = [], children }) {
  return (
    <div className={styles.hero}>
      <p className={styles.heroSummary}>{summary}</p>
      {children && <div className={styles.stage}>{children}</div>}
      {meta.length > 0 && (
        <dl className={styles.meta}>
          {meta.map(([k, v]) => (
            <div key={k} className={styles.metaItem}>
              <dt>{k}</dt>
              <dd>{v}</dd>
            </div>
          ))}
        </dl>
      )}
    </div>
  );
}

/* ---------- Usage ---------- */

export function Usage({ use = [], avoid = [] }) {
  return (
    <div className={styles.usage}>
      <div className={`${styles.usageCol} ${styles.usageUse}`}>
        <h4>Use it when</h4>
        <ul>{use.map((u, i) => <li key={i}>{u}</li>)}</ul>
      </div>
      <div className={`${styles.usageCol} ${styles.usageAvoid}`}>
        <h4>Use something else when</h4>
        <ul>{avoid.map((u, i) => <li key={i}>{u}</li>)}</ul>
      </div>
    </div>
  );
}

/* ---------- Do / Don't ---------- */

export function DoDont({ children }) {
  return <div className={styles.doDont}>{children}</div>;
}

export function Do({ caption, children }) {
  return (
    <figure className={`${styles.ddCard} ${styles.do}`}>
      <div className={styles.ddStage}>{children}</div>
      <figcaption>
        <strong>Do</strong>
        <span>{caption}</span>
      </figcaption>
    </figure>
  );
}

export function Dont({ caption, children }) {
  return (
    <figure className={`${styles.ddCard} ${styles.dont}`}>
      <div className={styles.ddStage}>{children}</div>
      <figcaption>
        <strong>Don't</strong>
        <span>{caption}</span>
      </figcaption>
    </figure>
  );
}

/* ---------- Anatomy ---------- */

export function Anatomy({ parts = [], children }) {
  return (
    <div className={styles.anatomy}>
      <div className={styles.stage}>{children}</div>
      <ol className={styles.anatomyLegend}>
        {parts.map(([name, text], i) => (
          <li key={i}>
            <span className={styles.marker}>{i + 1}</span>
            <div>
              <strong>{name}</strong>
              <span>{text}</span>
            </div>
          </li>
        ))}
      </ol>
    </div>
  );
}

export function Marker({ n, style }) {
  return (
    <span className={`${styles.marker} ${styles.markerAbs}`} style={style}>
      {n}
    </span>
  );
}

/* ---------- Verdict badge ---------- */

export function Verdict({ v }) {
  const cls =
    v === 'Meets' ? styles.vMeets : v === 'Partly' ? styles.vPartly : styles.vGap;
  return <span className={`${styles.badge} ${cls}`}>{v}</span>;
}

export function Status({ children }) {
  return <span className={styles.status}>{children}</span>;
}

/* ---------- Gallery ---------- */

export function Gallery({ children }) {
  return <div className={styles.gallery}>{children}</div>;
}

export function Card({ title, to, status, children, preview }) {
  const body = (
    <>
      <div className={styles.cardStage}>{preview}</div>
      <div className={styles.cardBody}>
        <div className={styles.cardTitle}>
          {title}
          {status && <span className={styles.cardStatus}>{status}</span>}
        </div>
        <div className={styles.cardText}>{children}</div>
      </div>
    </>
  );
  return to ? (
    <Link className={styles.card} to={to}>{body}</Link>
  ) : (
    <div className={`${styles.card} ${styles.cardDisabled}`}>{body}</div>
  );
}

/* ---------- States, storyboard, tokens, footnotes ---------- */

export function States({ children }) {
  return <div className={styles.states}>{children}</div>;
}

export function State({ name, note, children }) {
  return (
    <figure className={styles.stateCard}>
      <div className={styles.stateStage}>{children}</div>
      <figcaption>
        <strong>{name}</strong>
        {note && <span>{note}</span>}
      </figcaption>
    </figure>
  );
}

export function Storyboard({ children }) {
  const frames = React.Children.toArray(children);
  return (
    <div className={styles.storyboard}>
      {frames.map((f, i) => (
        <React.Fragment key={i}>
          {i > 0 && <div className={styles.storyArrow} aria-hidden="true">→</div>}
          {f}
        </React.Fragment>
      ))}
    </div>
  );
}

export function Frame({ step, title, children }) {
  return (
    <figure className={styles.frame}>
      <div className={styles.frameStage}>{children}</div>
      <figcaption>
        <span className={styles.marker}>{step}</span>
        <span>{title}</span>
      </figcaption>
    </figure>
  );
}

export function Swatches({ tokens = [] }) {
  return (
    <div className={styles.swatches}>
      {tokens.map(([name, value, use]) => (
        <div key={name} className={styles.swatch}>
          <span className={styles.swatchChip} style={{ background: value }} />
          <div>
            <code>{name}</code>
            <span className={styles.swatchValue}>{value}</span>
            {use && <span className={styles.swatchUse}>{use}</span>}
          </div>
        </div>
      ))}
    </div>
  );
}

export function Footnotes({ title = 'Settings and configuration', children }) {
  return (
    <aside className={styles.footnotes}>
      <div className={styles.footnotesTitle}>{title}</div>
      {children}
    </aside>
  );
}

/* ---------- Drawn mocks in the iceblue_c theme look ---------- */
/* Values come from theme.css.dsp of org.idempiere.zk.iceblue_c.theme */

const Lens = () => (
  <svg width="13" height="13" viewBox="0 0 16 16" aria-hidden="true">
    <circle cx="6.5" cy="6.5" r="4.5" fill="none" stroke="currentColor" strokeWidth="2" />
    <line x1="10" y1="10" x2="14.5" y2="14.5" stroke="currentColor" strokeWidth="2" />
  </svg>
);

const Chevron = () => (
  <svg width="11" height="11" viewBox="0 0 12 12" aria-hidden="true">
    <path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" strokeWidth="1.8" />
  </svg>
);

/*
  state: default | focus | mandatory | readonly | hover | busy
  kind:  search | list | text
*/
export function MockField({
  label = 'Business Partner',
  value = '',
  kind = 'search',
  state = 'default',
  mandatory = false,
  zoomable = false,
  list = null,
  width = 320,
  highlight = false,
}) {
  const empty = !value;
  const mandatoryEmpty = (mandatory || state === 'mandatory') && empty;
  const inputCls = [
    styles.mockInput,
    kind === 'search' ? styles.mockInputJoined : '',
    state === 'focus' ? styles.mockFocus : '',
    state === 'readonly' ? styles.mockReadOnly : '',
    mandatoryEmpty ? styles.mockMandatoryBorder : '',
  ].join(' ');
  return (
    <div className={`${styles.mock} ${styles.mockRow} ${highlight ? styles.mockHighlight : ''}`} style={{ width }}>
      <span
        className={`${styles.mockLabel} ${mandatoryEmpty ? styles.mockLabelMandatory : ''} ${
          zoomable ? styles.mockZoomable : ''
        }`}
      >
        {label}
        {(mandatory || state === 'mandatory') && <sup className={styles.mockStar}>*</sup>}
      </span>
      <span className={styles.mockControl}>
        <span className={inputCls}>
          {value}
          {kind === 'list' && <span className={styles.mockChevron}><Chevron /></span>}
        </span>
        {kind === 'search' && (
          <span
            className={`${styles.mockButton} ${state === 'hover' ? styles.mockButtonHover : ''} ${
              state === 'readonly' ? styles.mockReadOnly : ''
            } ${mandatoryEmpty ? styles.mockMandatoryBorder : ''}`}
          >
            {state === 'busy' ? <span className={styles.spinner} /> : <Lens />}
          </span>
        )}
        {list && (
          <span className={styles.mockList}>
            {list.map((l, i) => (
              <span key={i} className={i === 0 ? styles.mockListActive : ''}>{l}</span>
            ))}
          </span>
        )}
      </span>
    </div>
  );
}

export function MockDialog({ title, columns = [], rows = [], criteria = null, width = 340 }) {
  return (
    <div className={`${styles.mock} ${styles.mockDialog}`} style={{ width }}>
      <div className={styles.mockDialogTitle}>{title}</div>
      {criteria && (
        <div className={styles.mockCriteria}>
          {criteria.map(([k, v]) => (
            <span key={k}>
              <em>{k}</em>
              <b>{v}</b>
            </span>
          ))}
        </div>
      )}
      <table className={styles.mockTable}>
        <thead>
          <tr>{columns.map((c) => <th key={c}>{c}</th>)}</tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i} className={i === 0 ? styles.mockRowSel : ''}>
              {r.map((c, j) => <td key={j}>{c}</td>)}
            </tr>
          ))}
        </tbody>
      </table>
      <div className={styles.mockDialogFoot}>
        <span className={styles.mockBtn}>Cancel</span>
        <span className={`${styles.mockBtn} ${styles.mockBtnPrimary}`}>OK</span>
      </div>
    </div>
  );
}

/** Sub-tab strip of a window's detail pane. `active` is the index of the open tab. */
export function MockTabs({ tabs = [], active = 0 }) {
  return (
    <div className={styles.mockTabs} aria-hidden="true">
      {tabs.map((t, i) => (
        <span key={t} className={`${styles.mockTab} ${i === active ? styles.mockTabActive : ''}`}>{t}</span>
      ))}
    </div>
  );
}

export function MockPanel({ title, children, width = 380 }) {
  return (
    <div className={`${styles.mock} ${styles.mockPanel}`} style={{ width }}>
      {title && <div className={styles.mockPanelTitle}>{title}</div>}
      <div className={styles.mockPanelBody}>{children}</div>
    </div>
  );
}
