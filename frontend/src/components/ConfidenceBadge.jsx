export default function ConfidenceBadge({ level }) {
  return <span className={`confidence confidence--${level}`} aria-label={`${level} confidence`}><i aria-hidden="true" />{level} confidence</span>;
}
