export default function InsightCard({ image, title, text }) {
  return (
    <div className="insight-card">
      <img src={image} alt="insight" className="insight-img" />
      <h3>{title}</h3>
      <p>{text}</p>
    </div>
  );
}