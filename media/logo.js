// The Unflat logo. One board lying flat, two standing on it: a U.
// drawUnflat(canvas, 1024) draws the square icon. Pass a corner radius for rounded corners.
function drawUnflat(canvas, size = 1024, radius = 0) {
  canvas.width = canvas.height = size;
  const g = canvas.getContext('2d');
  g.scale(size / 1024, size / 1024);

  g.fillStyle = '#ffffff';
  g.beginPath();
  g.roundRect(0, 0, 1024, 1024, radius);
  g.fill();

  const flat = { top: '#ff9a6b', front: '#f2662b', side: '#c4481a' };
  const standing = { top: '#7ea6dc', front: '#17407f', side: '#0e2b59' };
  const width = 640, height = 660, thick = 168; // the U
  const dx = 104, dy = 92; // how far the boards go back
  const x = (1024 - width - dx) / 2, y = (1024 - height + dy) / 2;

  const face = (color, points) => {
    g.beginPath();
    points.forEach(([px, py]) => g.lineTo(px, py));
    g.closePath();
    g.fillStyle = g.strokeStyle = color;
    g.lineJoin = 'round';
    g.fill();
    g.stroke(); // hides the hairline between faces
  };
  const board = (c, x, y, w, h) => {
    face(c.top, [[x, y], [x + dx, y - dy], [x + w + dx, y - dy], [x + w, y]]);
    face(c.side, [[x + w, y], [x + w + dx, y - dy], [x + w + dx, y + h - dy], [x + w, y + h]]);
    face(c.front, [[x, y], [x + w, y], [x + w, y + h], [x, y + h]]);
  };
  board(flat, x, y + height - thick, width, thick);
  board(standing, x, y, thick, height - thick);
  board(standing, x + width - thick, y, thick, height - thick);
}
