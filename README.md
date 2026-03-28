# deepcfd-mcp

启动服务
git clone https://github.com/Gravity-art/deepcfd-mcp.git

pip install -r requirements.txt

python run.py

获取工具列表
curl http://localhost:8000/tools

示例
提交CFD任务
curl -X POST http://localhost:8000/tools/run_deepcfd \
-H "Content-Type: application/json" \
-d '{
  "geometry": "airfoil",
  "reynolds_number": 100000,
  "boundary_conditions": {"inlet": "velocity"}
}'
返回：
{
  "task_id": "xxx",
  "status": "submitted"
}

查询任务：
curl http://localhost:8000/tasks/{task_id}

