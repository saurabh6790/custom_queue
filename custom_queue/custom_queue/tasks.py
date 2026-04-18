import frappe

def test_custom_worker():
	frappe.enqueue(
		"custom_queue.custom_queue.custom_queue.tasks.test_task",
		queue="test",
		deduplicate=True,
	)

def test_task():
	frappe.logger().info("Test Task Executed")