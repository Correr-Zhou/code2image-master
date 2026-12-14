export interface Session {
    origin: string;
    token: string;
    artworkId: string;
    pid: number;
    locale: string;
    root: string;
}
export declare function activeSession(root: string): Promise<Session | null>;
export declare function openSession(root: string, args: string[]): Promise<Session>;
export declare function stopSession(root: string): Promise<boolean>;
