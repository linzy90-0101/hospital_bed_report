export type ThemeTokens = {
  meta: { name: string; mode?: 'light' | 'dark'; timezone?: string };
  color: { [k: string]: any; chartPalette?: string[] };
  typography: { [k: string]: string };
  spacing: { [k: string]: string };
  radii: { [k: string]: string };
  elevation?: { [k: string]: string };
};

function toCssVarName(path: string[]): string {
  return '--' + path.join('-').replace(/([A-Z])/g, '-$1').toLowerCase();
}

export function generateCssVars(tokens: ThemeTokens): { cssText: string; vars: Record<string, string> } {
  const vars: Record<string, string> = {};
  function walk(obj: any, prefix: string[] = []) {
    Object.entries(obj).forEach(([k, v]) => {
      const keyPath = [...prefix, k];
      if (v && typeof v === 'object' && !Array.isArray(v)) {
        walk(v, keyPath);
      } else {
        const name = toCssVarName(keyPath);
        vars[name] = String(v);
      }
    });
  }
  walk(tokens as any);
  const cssLines = Object.entries(vars).map(([k, v]) => `${k}: ${v};`);
  const cssText = `:root{\n${cssLines.join('\n')}\n}`;
  return { cssText, vars };
}

export function applyTokensToDocument(tokens: ThemeTokens) {
  const { vars } = generateCssVars(tokens);
  const root = typeof document !== 'undefined' ? document.documentElement : null;
  if (!root) return;
  Object.entries(vars).forEach(([k, v]) => {
    root.style.setProperty(k, v);
  });
}

export function getAntdTokenOverrides(tokens: ThemeTokens) {
  const c = tokens.color as any;
  return {
    token: {
      colorPrimary: c.primary,
      colorText: c.text,
      colorBgBase: c.bg,
      colorBgContainer: c.surface,
      colorTextSecondary: c['text-muted'] || c['text-muted'],
      borderRadius: tokens.radii?.md,
      colorSuccess: c.success,
      colorWarning: c.warning,
      colorError: c.error,
    },
  };
}

export function buildEchartsTheme(tokens: ThemeTokens) {
  const c = tokens.color as any;
  return {
    backgroundColor: c.bg,
    textStyle: { color: c.text, fontFamily: tokens.typography?.fontFamily },
    color: c.chartPalette || Object.values(c.region || {}),
    grid: { left: 12, right: 12, top: 12, bottom: 12 },
    categoryAxis: {
      axisLine: { lineStyle: { color: c['muted'] || c['text-muted'] } },
      axisLabel: { color: c.text },
    },
    valueAxis: {
      splitLine: { lineStyle: { color: 'rgba(255,255,255,0.04)' } },
      axisLine: { lineStyle: { color: c['muted'] || c['text-muted'] } },
      axisLabel: { color: c.text },
    },
    tooltip: {
      backgroundColor: c.surface,
      textStyle: { color: c.text },
    },
    legend: { textStyle: { color: c.text } },
  };
}
