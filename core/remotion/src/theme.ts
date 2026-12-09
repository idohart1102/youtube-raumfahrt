// Bảng màu và font của Raumzeugen (craft-playbook.md B.1). Không dùng cam hay vàng hổ phách.
// Giá trị đang dùng của bộ áo (skin) hiện hành. applySkin() ở gốc Episode ghi đè trước khi vẽ lớp con.
// Mặc định = bộ áo "raumzeugen" (skins.ts). Không dùng cam hay vàng hổ phách ở bộ áo nào giống Sternenakte.
export const C = {
  bg: '#05080f',
  ice: '#8fd3ff', // màu thông tin (card-rules: xanh băng)
  red: '#ff5a4f', // nguy hiểm, sai, cái chết
  white: '#e9eef5',
  box: 'rgba(5,8,15,0.72)', // dải tối sau thẻ và nhãn
};

export const FONT = {
  title: '"Barlow Condensed", sans-serif', // tên chương
  sans: '"IBM Plex Sans", sans-serif', // thẻ, phụ đề tiếng gốc
  mono: '"IBM Plex Mono", monospace', // nhãn, chú thích, tên vật trên sa bàn
  serif: '"IBM Plex Serif", serif', // lời trích, Italic
};

export const LOOK = {
  clipFilter: 'saturate(0.9) contrast(1.04)', // xử lý màu phim tư liệu (chỉ chỉnh nhẹ, không phục chế)
  stillFilter: 'contrast(1.03)',
  titleWeight: 600,
  titleCase: 'none' as 'none' | 'uppercase',
};

// Lề an toàn ở 1080p; mọi cỡ chữ tính theo khung 1920x1080 (renderer tự co theo opts.scale)
export const SAFE = {x: 64, y: 52} as const;

// giây tuyệt đối -> khung hình
export const toFrame = (s: number, fps: number) => Math.round(s * fps);

export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// smoothstep 0..1
export const ease = (k: number) => {
  const x = Math.min(1, Math.max(0, k));
  return x * x * (3 - 2 * x);
};

// [v59 thử nghiệm, research/visual-v59-proto/proposal-qc.md] thông số chữ trên hình bản 5.9 (đề xuất, CHƯA duyệt; chỉ dùng khi Episode.cards59).
// Vùng an toàn đáy: 0-40 px dành cho thanh điều khiển/thanh tiến độ YouTube (web + di động) và ảnh chụp màn hình bị xén; không chữ nào ở đây.
export const V59 = {
  bottomSafe: 40,
  bar: {bottom: 40, height: 30, font: 26, dot: 10},
  tier2: {font: 38, bottom: 104, left: 64, padY: 10, padL: 22, padR: 84, accent: 3},
  tier1: {kicker: 30, head: 104, sub: 36, left: 96, bottom: 150, top: 132, maxW: 1240},
  callout: {font: 32, sub: 24, stroke: 2.5, under: 7, dot: 6, ring: 15, padX: 18, padY: 10, accent: 3},
  bracket: {stroke: 3, under: 7, armMin: 16, armMax: 44, armK: 0.22, pad: 14},
} as const;
