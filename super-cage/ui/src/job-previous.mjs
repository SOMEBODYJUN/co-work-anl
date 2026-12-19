// A missing previous job means the action started while the workbench was
// idle. It must not match the absent current job and leave the action pending.
export function matchesPreviousJob(currentID, previousID) {
  return Boolean(previousID) && currentID === previousID;
}
