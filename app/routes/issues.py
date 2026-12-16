from fastapi import APIRouter, HTTPException, status
import uuid
from app.schemas import IssueCreate, IssueOut, IssueUpdate, IssueStatus
from app.storage import load_data, save_data
router = APIRouter(prefix="/api/v1/issues", tags=["Issues"])


@router.get("", response_model=list[IssueOut])
def get_issues():
    """Get all issues."""
    issues = load_data()
    return issues





@router.post("/", response_model=IssueOut, status_code=status.HTTP_201_CREATED)
def create_issue(payload: IssueCreate):
    """
    Create new issue
    The issue is persisted to data/issues.json
    """
    issues = load_data()

    new_issue = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority.value,
        "status": "open",
    }

    issues.append(new_issue)
    save_data(issues)

    return new_issue


@router.get("/{issue_id}", response_model=IssueOut)
def get_issue(issue_id:str):
    issues=load_data()
    for issue in issues:
        if issue["id"]==issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Issue not found")

@router.put("/{issue_id}", response_model=IssueOut)
def update_issue(issue_id:str, payload:IssueUpdate):
    """Update an exsisting issue"""
    issues=load_data()
    for index, issue in enumerate(issues):
        if issue["id"]==issue_id:
            update_issue=issue.copy()
            if payload.title is not None:
                update_issue["title"] = payload.title
            if payload.description is not None:
                update_issue["description"]=payload.description
            if payload.priority is not None:
                update_issue["priority"]=payload.priority

            if payload.status is not None:
                update_issue["status"]=payload.status
            issue[index]=update_issue
            save_data(issues)
            return update_issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Isuue not found")
    
@router.delete("/{issue_id}", response_model=IssueOut)
def delete_issue(issue_id:str, payload:IssueUpdate):
    issues=load_data()
    for issue in issues:
        if issue["id"]==issue_id:
            issues.pop(issue)
            save_data(issues)
            return 
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Isuue not found")



