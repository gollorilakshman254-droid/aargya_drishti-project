
from app.core.roles import UserRole
from app.core.permission import has_permission


# Test 1: Health Worker
assert has_permission(
    UserRole.HEALTH_WORKER, "register_patient"
) == True

# Test 2: Medical Officer
assert has_permission(
    UserRole.MEDICAL_OFFICER, "clinical_review"
) == True

# Test 3: Specialist
assert has_permission(
    UserRole.SPECIALIST, "order_investigation"
) == True

# Test 4: Navigator
assert has_permission(
    UserRole.NAVIGATOR, "manage_navigation_tasks"
) == True

# Test 5: District Admin
assert has_permission(
    UserRole.DISTRICT_ADMIN, "view_aggregate_dashboard"
) == True

# Test 6: Unauthorized permission
assert has_permission(
    UserRole.HEALTH_WORKER, "enter_diagnosis"
) == False


print("All 6 permission tests passed!")
