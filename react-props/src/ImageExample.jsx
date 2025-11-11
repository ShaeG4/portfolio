export default function ImageExample({className, onClick, src, alt, text}) {
    return (
        <div className={className} onClick={onClick}>
        <img src={src} alt={alt} width="200" />
        <p>{text}</p>
        </div>
    );
}
