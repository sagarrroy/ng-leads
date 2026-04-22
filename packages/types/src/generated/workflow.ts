// Auto-generated from Python Pydantic models.

export type WorkflowStatus = "PENDING" | "RUNNING" | "WAITING_REVIEW" | "COMPLETED" | "FAILED";
export type WorkflowType = "RESEARCH" | "ENRICH" | "SCORE" | "GENERATE" | "CAMPAIGN";

export interface AgentLog {
  agent: string;
  action: string;
  message: string;
  timestamp: string;
  metadata?: Record<string, unknown>;
}

export interface WorkflowJob {
  id: string;
  type: WorkflowType;
  status: WorkflowStatus;
  progress: number;
  currentNode?: string;
  agentLogs: AgentLog[];
  input: Record<string, unknown>;
  output?: Record<string, unknown>;
  error?: string;
  startedAt?: string;
  completedAt?: string;
  createdAt: string;
}

// SSE event types from /api/workflow/research
export interface SSEJobIdEvent {
  type: "job_id";
  jobId: string;
}

export interface SSELogEvent {
  type: "log";
  log: AgentLog;
}

export interface SSEProgressEvent {
  type: "progress";
  progress: number;
}

export interface SSEResultsEvent {
  type: "results";
  jobId: string;
  total: number;
  hot: number;
  warm: number;
  leads: Array<{
    id: string;
    name: string;
    compositeScore: number;
    warmthTier: string;
    signalScore: number;
  }>;
}

export interface SSEDoneEvent {
  type: "done";
  jobId: string;
}

export interface SSEErrorEvent {
  type: "error";
  error: string;
}

export type SSEEvent = SSEJobIdEvent | SSELogEvent | SSEProgressEvent | SSEResultsEvent | SSEDoneEvent | SSEErrorEvent;
