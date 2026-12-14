import type { EnvironmentFileV1, NodeEnvironmentBinding } from './environments/contract.js';

export type Json = null | boolean | number | string | Json[] | { [key: string]: Json };
export type JsonObject = { [key: string]: Json };
export interface Canvas { width: number; height: number; colorSpace: 'srgb'; alpha: 'straight' }
export interface ArtifactRef { node: string; output: string }
export type InputRef = ArtifactRef | { file: string };
export interface OutputSpec { mediaType: string; width?: number; height?: number }
export interface NodeSpec {
  id: string;
  backend: string;
  entry: string;
  sources: string[];
  paramKeys: string[];
  inputs: Record<string, InputRef>;
  outputs: Record<string, OutputSpec>;
  options: JsonObject;
  cache?: { deterministic: true };
}
export interface ProjectV1 {
  schemaVersion: 1;
  canvas: Canvas;
  paramsFile: string;
  environmentFile?: string;
  dependencies: string[]; // Dependency declarations to deliver, such as package, lock, and requirements files.
  nodes: NodeSpec[];
  exports: Record<string, ArtifactRef>; // Keys are relative paths within the export bundle’s exports/ directory.
}
export interface LoadedProject {
  root: string;
  manifest: ProjectV1;
  params: JsonObject;
  order: NodeSpec[];
  environment?: EnvironmentFileV1;
}
export interface ArtifactMeta {
  role?: string;
  viewBox?: [number, number, number, number];
  transform?: [number, number, number, number, number, number];
  editable?: string[];
  losses?: string[];
}
export interface ProducedArtifact extends ArtifactMeta { path: string; mediaType: string }
export interface ResolvedArtifact extends ProducedArtifact {
  id: string; // nodeId/outputName
  absolutePath: string; // For local execution only. Convert to a relative path when writing records.
  sha256: string;
  width?: number;
  height?: number;
}
export interface WorkerInput extends ArtifactMeta {
  path: string;
  sha256: string;
  mediaType?: string;
  width?: number;
  height?: number;
}
export interface WorkerRequest {
  protocolVersion: 1;
  nodeId: string;
  canvas: Canvas;
  params: JsonObject;
  inputs: Record<string, WorkerInput>;
  outputDir: string;
}
export interface WorkerResponse {
  protocolVersion: 1;
  artifacts: Record<string, ProducedArtifact>;
  diagnostics: string[];
}
export type BrowserRequest = Omit<WorkerRequest, 'outputDir'>;
export interface BrowserState { request: BrowserRequest; ready: boolean; error: string | null }
export interface HostConfig {
  node?: string;
  python?: string;
  browser?: string;
  browserArgs?: string[];
  timeoutMs?: number; // Defaults to 60000. The user can override it.
}
export interface EnvironmentInfo {
  backend: string;
  adapterVersion: string;
  fingerprint: string;
  cacheEligible: boolean;
  evidence: JsonObject;
  cacheReason?: string;
}
export interface AdapterContext {
  projectRoot: string; // Root directory for the current snapshot.
  dependencyRoot: string; // Actual package installation path. Keep it out of portable artwork declarations.
  node: NodeSpec;
  request: WorkerRequest;
  requestPath: string;
  responsePath: string;
  workDir: string;
  host: HostConfig;
  environment?: EnvironmentInfo; // Observed probe results for this node, including evidence of a reused or dedicated environment binding.
  signal?: AbortSignal;
}
export interface BackendAdapter {
  id: string;
  probe(host: HostConfig, project: LoadedProject): Promise<EnvironmentInfo>;
  run(context: AdapterContext): Promise<AdapterResult>;
}
export interface Check {
  subject: string;
  kind: string;
  status: 'pass' | 'fail' | 'not-measured';
  detail: string;
}
export interface AdapterResult {
  response: WorkerResponse;
  checks: Check[]; // Observed adapter loading and readiness checks. The core checks files separately.
  evidence: JsonObject; // Runtime observations such as browser version, GPU, and asset information.
}
export interface NodeRecord {
  id: string;
  status: 'rendered' | 'cached' | 'failed';
  elapsedMs: number;
  environment: EnvironmentInfo;
  runtimeEvidence: JsonObject;
  params: JsonObject;
  artifacts: Record<string, ProducedArtifact & { sha256: string; width?: number; height?: number }>;
  logPath: string; // Relative to the current run directory.
}
export interface RunRecord {
  schemaVersion: 1;
  runtime: { sourceHash: string };
  runId: string;
  status: 'success' | 'failed';
  sourceDigest: string;
  elapsedMs: number;
  nodes: NodeRecord[];
  checks: Check[];
  exports: Record<string, string>; // Artifact names mapped to actual artifact paths relative to the current run directory.
  error?: { code: string; message: string; nodeId?: string };
}
export interface RunOptions {
  host: HostConfig;
  environmentBindings?: Record<string, NodeEnvironmentBinding>;
  targets?: string[]; // Select by key in exports. All exports are included by default.
  cache: boolean; // The CLI defaults to false. The node must also explicitly declare deterministic.
  signal?: AbortSignal;
  onSnapshot?: (captured: { project: LoadedProject; runDir: string; sourceDigest: string }) => void | Promise<void>;
}
export interface RunResult { runDir: string; record: RunRecord }
