export class ArtworkError extends Error {
  constructor(public readonly code: string, message: string, public readonly nodeId?: string) {
    super(message);
    this.name = 'ArtworkError';
  }
}
