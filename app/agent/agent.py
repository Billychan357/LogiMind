from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

from app import config
from app.agent import tools,prompts

gateway_model = ChatOpenAI(
    model="deepseek-flash",
    base_url="https://api.deepseek.com",
    api_key=config.DS_API_KEY
)

agent = create_agent(model=gateway_model,
                     tools=[tools.get_inventory_alerts,tools.get_inventory_by_warehouse_id,
                            tools.get_orders_by_warehouse,tools.inbound_prod,
                            tools.outbound_prod,tools.plan_routing,
                            tools.get_product_list,tools.get_warehouse_list],
                    system_prompt=prompts.system_msg)


