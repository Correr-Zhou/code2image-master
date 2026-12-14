export declare function element<K extends keyof HTMLElementTagNameMap>(tag: K, className?: string, text?: string): HTMLElementTagNameMap[K];
export declare function button(label: string, action: () => unknown, className?: string): HTMLButtonElement;
export declare function field(label: string, input: HTMLElement): HTMLLabelElement;
export declare function option(value: string, label: string): HTMLOptionElement;
