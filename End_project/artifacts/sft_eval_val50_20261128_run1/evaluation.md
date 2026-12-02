# Agent 实际效果评测

结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。

参考答案只在模型运行结束后读取。缺失结构化提交按失败计；纯文字回答未做自动语义评分。

历史提示词没有强制结构化输出的任务，记录 submission_contract_requested=false；其0分表示未满足当前交付规范，不能解释成自然语言中的所有事实都错。

| 任务 | 整题准确率 | 字段匹配率 | 工具成功率 | 耗时/秒 | 输出 tokens/秒 | API费用 | 结论 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 21c3d4e5a0614191e11d55713232e4db | 100.0% | 100.0% | 100.0% | 561.641 | 2.482 | 0.0 USD | scored |
| bf813189fc6640c45b548696cc9b4219 | 0.0% | 31.4% | 100.0% | 1000.11 | 1.2749 | 0.0 USD | REFERENCE_MISMATCH, RUN_NOT_COMPLETED |
| ed909817f48b358af93551a9f0c7751a | 100.0% | 100.0% | 100.0% | 354.625 | 4.2919 | 0.0 USD | scored |
| 468468e59dc4ee94b5a2c0c5da79e4bc | 100.0% | 100.0% | 100.0% | 833.781 | 3.5369 | 0.0 USD | scored |
| 5fc8bf28eec5253836d17a8fb1ed18da | 0.0% | 84.6% | 100.0% | 449.578 | 5.1426 | 0.0 USD | REFERENCE_MISMATCH, RUN_NOT_COMPLETED |
| 479170a1ca62896400a0e197f6b2fdeb | 100.0% | 100.0% | 100.0% | 490.578 | 6.9571 | 0.0 USD | scored |
| 7f997d6ed7aa6422de146a5b31739cf0 | 100.0% | 100.0% | 100.0% | 106.016 | 13.281 | 0.0 USD | scored |
| 3ddbe5aad5849a4d24754cdbc8498bc7 | 0.0% | 25.7% | 100.0% | 919.906 | 4.2222 | 0.0 USD | REFERENCE_MISMATCH, RUN_NOT_COMPLETED |
| d2b7626c6102419a57fc610c02142024 | 100.0% | 100.0% | 100.0% | 156.578 | 11.0999 | 0.0 USD | scored |
| 434488fe8701e3af19135e318acc42ca | 100.0% | 100.0% | 100.0% | 131.531 | 13.5101 | 0.0 USD | scored |
| 57fa52b1095d682898df7fa9d77ec043 | 100.0% | 100.0% | 100.0% | 351.812 | 8.5358 | 0.0 USD | scored |
| 8a91d6131c96cfd5abf66c6bd985f2f6 | 100.0% | 100.0% | 100.0% | 111.406 | 15.3403 | 0.0 USD | scored |
| cffa67df53c4fdefeabe3a84dbe67ae1 | 100.0% | 100.0% | 100.0% | 165.266 | 15.1271 | 0.0 USD | scored |
| bd5d5f9c3276a58df77a2419a5efad6c | 100.0% | 100.0% | 100.0% | 115.546 | 15.2753 | 0.0 USD | scored |
| 6d55f5c4bbf5103dbba06e87cac23b9c | 100.0% | 100.0% | 100.0% | 177.172 | 14.6524 | 0.0 USD | scored |
| 75216dd2720419476f3d29de0d924992 | 100.0% | 100.0% | 100.0% | 128.844 | 14.8707 | 0.0 USD | scored |
| 8cd876aedfccd2c3e723c499c8ca29ba | 0.0% | 97.1% | 100.0% | 199.297 | 15.2687 | 0.0 USD | REFERENCE_MISMATCH |
| 330a87c29959c593780eacca69429c78 | 100.0% | 100.0% | 100.0% | 114.328 | 15.0269 | 0.0 USD | scored |
| f18646ac434add104caf416811a73193 | 100.0% | 100.0% | 100.0% | 109.343 | 13.2702 | 0.0 USD | scored |
| e77a7d0e9aa1818c036bbec6afafbcb6 | 0.0% | 0.0% | 100.0% | 81.312 | 8.0554 | 0.0 USD | MISSING_STRUCTURED_SUBMISSION, RUN_NOT_COMPLETED |
| 74a7fa70d9396ddf3d5ac116e84017da | 100.0% | 100.0% | 92.9% | 455.063 | 9.1614 | 0.0 USD | scored |
| c4f31b0cd50d13bde1a9b4eb712008dc | 100.0% | 100.0% | 100.0% | 175.297 | 15.2541 | 0.0 USD | scored |
| 30a7a37087ff15f5fc67b95c6eaba71e | 100.0% | 100.0% | 100.0% | 165.656 | 11.9887 | 0.0 USD | scored |
| 1e9c2bdb06a0d03adfc9f4a70b9819b6 | 100.0% | 100.0% | 100.0% | 216.75 | 14.5283 | 0.0 USD | scored |
| d06f45da76c85fcfc23c4e286e2e14d6 | 100.0% | 100.0% | 100.0% | 95.437 | 15.1514 | 0.0 USD | scored |
| d2b82257bd75cfa1b5ff7e950720c472 | 100.0% | 100.0% | 100.0% | 202.219 | 14.9689 | 0.0 USD | scored |
| 8edf039760facb291bb29f04aa0bc78d | 100.0% | 100.0% | 100.0% | 115.844 | 15.2446 | 0.0 USD | scored |
| 01b486c3b0d11490d9b3d0369b87ebd4 | 100.0% | 100.0% | 100.0% | 171.891 | 10.6696 | 0.0 USD | scored |
| 04e52fd7f0d95f9b37f1bc9759c00f0d | 0.0% | 97.1% | 100.0% | 144.281 | 15.1025 | 0.0 USD | REFERENCE_MISMATCH |
| 77d7162fc3232d686b084d11504819d3 | 100.0% | 100.0% | 100.0% | 93.0 | 15.1613 | 0.0 USD | scored |
| 12a128e47de3108008b89af120c4d872 | 100.0% | 100.0% | 100.0% | 185.954 | 14.5789 | 0.0 USD | scored |
| 6f4bb6548af752085cd0d16ac602d440 | 100.0% | 100.0% | 100.0% | 121.766 | 13.411 | 0.0 USD | scored |
| 73345cbf2c62fcbde7e5ebfc212ad29f | 100.0% | 100.0% | 100.0% | 186.047 | 14.6737 | 0.0 USD | scored |
| 68296c053f8f16b2ad8a6d0f86b3c06a | 100.0% | 100.0% | 100.0% | 123.359 | 15.2239 | 0.0 USD | scored |
| d2382b88ade3ed723fda39ea95ad50f5 | 100.0% | 100.0% | 100.0% | 222.719 | 15.0414 | 0.0 USD | scored |
| 4ac9079cd1a9a6e4f188c19fbab1a43a | 100.0% | 100.0% | 84.6% | 172.86 | 11.8246 | 0.0 USD | scored |
| a7e6681e1d9210bd8266050c2521dfda | 100.0% | 100.0% | 100.0% | 100.609 | 13.299 | 0.0 USD | scored |
| fb0a91987e06dd6996b831fc7a3d9ed1 | 100.0% | 100.0% | 100.0% | 191.687 | 14.8732 | 0.0 USD | scored |
| 035929229afc58f1cf56283b97daecbd | 100.0% | 100.0% | 100.0% | 100.281 | 14.9281 | 0.0 USD | scored |
| fe24f5375fed04e7472a53d33c16a262 | 100.0% | 100.0% | 100.0% | 186.219 | 15.1542 | 0.0 USD | scored |
| ebe4143e309a9a9038e50351c7ab085c | 0.0% | 84.6% | 100.0% | 187.328 | 13.1694 | 0.0 USD | REFERENCE_MISMATCH, RUN_NOT_COMPLETED |
| 6ae2b64ff8bae46b5b50aa337ff5fcd2 | 100.0% | 100.0% | 100.0% | 180.438 | 14.8306 | 0.0 USD | scored |
| d270f3bb50f36763edbe7164838994a0 | 100.0% | 100.0% | 100.0% | 94.641 | 15.3105 | 0.0 USD | scored |
| c30f0286048da88d1ed30e915fb97033 | 100.0% | 100.0% | 100.0% | 400.093 | 11.1849 | 0.0 USD | scored |
| eb9a2829dc13548b19b940cb0ae39d0e | 100.0% | 100.0% | 100.0% | 89.125 | 15.2034 | 0.0 USD | scored |
| 884760a57d04feae53a54d836898f65f | 100.0% | 100.0% | 100.0% | 119.625 | 15.0637 | 0.0 USD | scored |
| 4c77bf5bb2f45b005286192ffad584f0 | 100.0% | 100.0% | 100.0% | 417.094 | 7.4803 | 0.0 USD | scored |
| e4687b3effc9622e2070c12b75a65212 | 100.0% | 100.0% | 100.0% | 107.796 | 15.3716 | 0.0 USD | scored |
| 7ceb1db6f097025c0d80ec6faff76a88 | 100.0% | 100.0% | 100.0% | 196.031 | 14.7375 | 0.0 USD | scored |
| 71bf919b9f8768e6932b17b6233317c3 | 100.0% | 100.0% | 100.0% | 117.297 | 14.8512 | 0.0 USD | scored |

本地 API 费用为 0；硬件及电费未实测。算力估价仅在用户配置每小时单价时计算。

## 汇总

```json
{
  "tasks": 50,
  "kinds": [
    "local_transformers"
  ],
  "stop_reasons": {
    "completed": 45,
    "timeout": 1,
    "decision_budget": 3,
    "api_error:INVALID_LOCAL_TOOL_CALL": 1
  },
  "decisions": 323,
  "tool_calls": 589,
  "cost": {
    "currency": "USD",
    "api_fee": 0.0,
    "api_fee_status": "see_task_costs",
    "compute_fee_estimate": null,
    "compute_fee_status": "not_configured_for_all_tasks",
    "elapsed_seconds": 11895.077,
    "reported_token_usage": {
      "prompt_tokens": 1454153,
      "completion_tokens": 112154,
      "total_tokens": 1566307
    },
    "token_usage_complete": false
  },
  "accuracy": 0.86,
  "evaluation": {
    "status": "scored",
    "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
    "tasks_scored": 50,
    "correct_tasks": 43,
    "tasks_excluded": 0,
    "legacy_prompt_tasks": 0,
    "submission_rate": 0.98,
    "field_accuracy": 0.9197530864197531,
    "tool_validated_tasks": 46,
    "submission_validated_tasks": 45,
    "failure_reasons": {
      "REFERENCE_MISMATCH": 6,
      "RUN_NOT_COMPLETED": 5,
      "MISSING_STRUCTURED_SUBMISSION": 1
    },
    "natural_language_report_scored": false
  },
  "model_effect_verified": false,
  "task_results": [
    {
      "task_id": "21c3d4e5a0614191e11d55713232e4db",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 561.641,
      "token_usage": {
        "prompt_tokens": 16246,
        "completion_tokens": 1394,
        "total_tokens": 17640
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 561.641,
        "reported_token_usage": {
          "prompt_tokens": 16246,
          "completion_tokens": 1394,
          "total_tokens": 17640
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 2.482,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "10d0be9599be29de40b12d3207365a1e"
          ],
          "submitted_order_ids": [
            "10d0be9599be29de40b12d3207365a1e"
          ],
          "orders": [
            {
              "order_id": "10d0be9599be29de40b12d3207365a1e",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "bf813189fc6640c45b548696cc9b4219",
      "kind": "local_transformers",
      "stop_reason": "timeout",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 14,
      "elapsed_seconds": 1000.11,
      "token_usage": {
        "prompt_tokens": 24732,
        "completion_tokens": 1275,
        "total_tokens": 26007
      },
      "accuracy": 0.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 1000.11,
        "reported_token_usage": {
          "prompt_tokens": 24732,
          "completion_tokens": 1275,
          "total_tokens": 26007
        },
        "token_usage_complete": false,
        "reported_output_tokens_per_second": 1.2749,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "last_validation_call",
        "submission_present": true,
        "submission_validated": false,
        "failure_reasons": [
          "REFERENCE_MISMATCH",
          "RUN_NOT_COMPLETED"
        ],
        "scores": {
          "plan_exact_match": false,
          "field_accuracy": 0.314286,
          "matched_fields": 11,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "04399bab7aacceedb34e72ef4235236b",
            "bfa04e0466136d37c1d991c5f9cec359",
            "fefe384c5a9d630915a85cd9829481be"
          ],
          "submitted_order_ids": [
            "04399bab7aacceedb34e72ef4235236b",
            "bfa04e0466136d37c1d991c5f9cec359",
            "fefe384c5a9d630915a85cd9829481be"
          ],
          "orders": [
            {
              "order_id": "04399bab7aacceedb34e72ef4235236b",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 3,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "expected_cents",
                  "expected": 15730,
                  "actual": null
                },
                {
                  "field": "received_cents",
                  "expected": 15730,
                  "actual": null
                },
                {
                  "field": "refunded_cents",
                  "expected": 5243,
                  "actual": null
                },
                {
                  "field": "pending_refund_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_cents",
                  "expected": 10487,
                  "actual": null
                },
                {
                  "field": "collection_gap_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_vs_original_cents",
                  "expected": 5243,
                  "actual": null
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [],
                  "actual": null
                }
              ]
            },
            {
              "order_id": "bfa04e0466136d37c1d991c5f9cec359",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 3,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "expected_cents",
                  "expected": 15791,
                  "actual": null
                },
                {
                  "field": "received_cents",
                  "expected": 15791,
                  "actual": null
                },
                {
                  "field": "refunded_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_cents",
                  "expected": 15791,
                  "actual": null
                },
                {
                  "field": "collection_gap_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_vs_original_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [],
                  "actual": null
                }
              ]
            },
            {
              "order_id": "fefe384c5a9d630915a85cd9829481be",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 3,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "expected_cents",
                  "expected": 12826,
                  "actual": null
                },
                {
                  "field": "received_cents",
                  "expected": 12826,
                  "actual": null
                },
                {
                  "field": "refunded_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_cents",
                  "expected": 12826,
                  "actual": null
                },
                {
                  "field": "collection_gap_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_vs_original_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [],
                  "actual": null
                }
              ]
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 14,
          "successful_calls": 14,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 14,
      "successful_calls": 14,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "ed909817f48b358af93551a9f0c7751a",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 354.625,
      "token_usage": {
        "prompt_tokens": 18204,
        "completion_tokens": 1522,
        "total_tokens": 19726
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 354.625,
        "reported_token_usage": {
          "prompt_tokens": 18204,
          "completion_tokens": 1522,
          "total_tokens": 19726
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 4.2919,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "61aa1eb4f2e9ff51bd27052b4229a998"
          ],
          "submitted_order_ids": [
            "61aa1eb4f2e9ff51bd27052b4229a998"
          ],
          "orders": [
            {
              "order_id": "61aa1eb4f2e9ff51bd27052b4229a998",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "468468e59dc4ee94b5a2c0c5da79e4bc",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 15,
      "elapsed_seconds": 833.781,
      "token_usage": {
        "prompt_tokens": 34681,
        "completion_tokens": 2949,
        "total_tokens": 37630
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 833.781,
        "reported_token_usage": {
          "prompt_tokens": 34681,
          "completion_tokens": 2949,
          "total_tokens": 37630
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 3.5369,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "91f1f76ed01471b8381be7cf66dc5619",
            "c8a4af0be858d7845052792eac2c03d7",
            "eb569e85c639321876a37822de05686a"
          ],
          "submitted_order_ids": [
            "91f1f76ed01471b8381be7cf66dc5619",
            "c8a4af0be858d7845052792eac2c03d7",
            "eb569e85c639321876a37822de05686a"
          ],
          "orders": [
            {
              "order_id": "91f1f76ed01471b8381be7cf66dc5619",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "c8a4af0be858d7845052792eac2c03d7",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "eb569e85c639321876a37822de05686a",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 15,
          "successful_calls": 15,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 15,
      "successful_calls": 15,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "5fc8bf28eec5253836d17a8fb1ed18da",
      "kind": "local_transformers",
      "stop_reason": "decision_budget",
      "model_connected": true,
      "decisions": 12,
      "tool_calls": 17,
      "elapsed_seconds": 449.578,
      "token_usage": {
        "prompt_tokens": 74609,
        "completion_tokens": 2312,
        "total_tokens": 76921
      },
      "accuracy": 0.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 449.578,
        "reported_token_usage": {
          "prompt_tokens": 74609,
          "completion_tokens": 2312,
          "total_tokens": 76921
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 5.1426,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": false,
        "failure_reasons": [
          "REFERENCE_MISMATCH",
          "RUN_NOT_COMPLETED"
        ],
        "scores": {
          "plan_exact_match": false,
          "field_accuracy": 0.846154,
          "matched_fields": 11,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "3b50b6109aa5b7db4c695574ba4a4c41"
          ],
          "submitted_order_ids": [
            "3b50b6109aa5b7db4c695574ba4a4c41"
          ],
          "orders": [
            {
              "order_id": "3b50b6109aa5b7db4c695574ba4a4c41",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 9,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "pending_refund_cents",
                  "expected": 5728,
                  "actual": 0
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [
                    "703e5c8221bf248d3afcd4170a37d6b4"
                  ],
                  "actual": [
                    "703e5c8221bf248d3afcd4170a37d6b4"
                  ]
                }
              ]
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 17,
          "successful_calls": 17,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 3,
          "last_validation_valid": false,
          "validation_passed": false
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 17,
      "successful_calls": 17,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 3,
      "last_validation_valid": false,
      "validation_passed": false
    },
    {
      "task_id": "479170a1ca62896400a0e197f6b2fdeb",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 8,
      "tool_calls": 18,
      "elapsed_seconds": 490.578,
      "token_usage": {
        "prompt_tokens": 42582,
        "completion_tokens": 3413,
        "total_tokens": 45995
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 490.578,
        "reported_token_usage": {
          "prompt_tokens": 42582,
          "completion_tokens": 3413,
          "total_tokens": 45995
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 6.9571,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "2aa52c3a919e5d5f60d46050d53c39c2",
            "e398aec0ef1865846262935e2c7df8c0",
            "e5beee1b3623cdff90232bbbe6377dad"
          ],
          "submitted_order_ids": [
            "2aa52c3a919e5d5f60d46050d53c39c2",
            "e398aec0ef1865846262935e2c7df8c0",
            "e5beee1b3623cdff90232bbbe6377dad"
          ],
          "orders": [
            {
              "order_id": "2aa52c3a919e5d5f60d46050d53c39c2",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "e398aec0ef1865846262935e2c7df8c0",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "e5beee1b3623cdff90232bbbe6377dad",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [
            "384dad9488bd17041d976757283a00d4",
            "bede0f32adf6a83cc15ce7f7b53ce973"
          ],
          "submitted_unallocated_transaction_ids": [
            "bede0f32adf6a83cc15ce7f7b53ce973",
            "384dad9488bd17041d976757283a00d4"
          ]
        },
        "tool_metrics": {
          "executed_calls": 18,
          "successful_calls": 18,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 2,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 18,
      "successful_calls": 18,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 2,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "7f997d6ed7aa6422de146a5b31739cf0",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 106.016,
      "token_usage": {
        "prompt_tokens": 16308,
        "completion_tokens": 1408,
        "total_tokens": 17716
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 106.016,
        "reported_token_usage": {
          "prompt_tokens": 16308,
          "completion_tokens": 1408,
          "total_tokens": 17716
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 13.281,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "21604e0c15c8f114bca8e058eb2916a3"
          ],
          "submitted_order_ids": [
            "21604e0c15c8f114bca8e058eb2916a3"
          ],
          "orders": [
            {
              "order_id": "21604e0c15c8f114bca8e058eb2916a3",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "3ddbe5aad5849a4d24754cdbc8498bc7",
      "kind": "local_transformers",
      "stop_reason": "decision_budget",
      "model_connected": true,
      "decisions": 12,
      "tool_calls": 25,
      "elapsed_seconds": 919.906,
      "token_usage": {
        "prompt_tokens": 88412,
        "completion_tokens": 3884,
        "total_tokens": 92296
      },
      "accuracy": 0.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 919.906,
        "reported_token_usage": {
          "prompt_tokens": 88412,
          "completion_tokens": 3884,
          "total_tokens": 92296
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 4.2222,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "last_validation_call",
        "submission_present": true,
        "submission_validated": false,
        "failure_reasons": [
          "REFERENCE_MISMATCH",
          "RUN_NOT_COMPLETED"
        ],
        "scores": {
          "plan_exact_match": false,
          "field_accuracy": 0.257143,
          "matched_fields": 9,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "4e46514bdc98305a78f3435525422081",
            "9765fa7a50c9e516fdfbdde824404756",
            "f307504550c093e0aed31abfbeb87341"
          ],
          "submitted_order_ids": [
            "4e46514bdc98305a78f3435525422081",
            "9765fa7a50c9e516fdfbdde824404756",
            "f307504550c093e0aed31abfbeb87341"
          ],
          "orders": [
            {
              "order_id": "4e46514bdc98305a78f3435525422081",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 3,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "expected_cents",
                  "expected": 16388,
                  "actual": null
                },
                {
                  "field": "received_cents",
                  "expected": 16388,
                  "actual": null
                },
                {
                  "field": "refunded_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_cents",
                  "expected": 16388,
                  "actual": null
                },
                {
                  "field": "collection_gap_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_vs_original_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [],
                  "actual": null
                }
              ]
            },
            {
              "order_id": "9765fa7a50c9e516fdfbdde824404756",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 2,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "expected_cents",
                  "expected": 17269,
                  "actual": null
                },
                {
                  "field": "received_cents",
                  "expected": 17269,
                  "actual": null
                },
                {
                  "field": "refunded_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_cents",
                  "expected": 17269,
                  "actual": null
                },
                {
                  "field": "collection_gap_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_vs_original_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "receipt_ids",
                  "expected": [
                    "9b428235e031091f996863791a3827a3"
                  ],
                  "actual": []
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [],
                  "actual": null
                }
              ]
            },
            {
              "order_id": "f307504550c093e0aed31abfbeb87341",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 3,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "expected_cents",
                  "expected": 6100,
                  "actual": null
                },
                {
                  "field": "received_cents",
                  "expected": 6100,
                  "actual": null
                },
                {
                  "field": "refunded_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_cents",
                  "expected": 6100,
                  "actual": null
                },
                {
                  "field": "collection_gap_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_vs_original_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [],
                  "actual": null
                }
              ]
            }
          ],
          "unallocated_exact": false,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": [
            "9b428235e031091f996863791a3827a3"
          ]
        },
        "tool_metrics": {
          "executed_calls": 25,
          "successful_calls": 25,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 7,
          "last_validation_valid": false,
          "validation_passed": false
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 25,
      "successful_calls": 25,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 7,
      "last_validation_valid": false,
      "validation_passed": false
    },
    {
      "task_id": "d2b7626c6102419a57fc610c02142024",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 6,
      "tool_calls": 9,
      "elapsed_seconds": 156.578,
      "token_usage": {
        "prompt_tokens": 20539,
        "completion_tokens": 1738,
        "total_tokens": 22277
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 156.578,
        "reported_token_usage": {
          "prompt_tokens": 20539,
          "completion_tokens": 1738,
          "total_tokens": 22277
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 11.0999,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "082242775a54782499f8320401414af7"
          ],
          "submitted_order_ids": [
            "082242775a54782499f8320401414af7"
          ],
          "orders": [
            {
              "order_id": "082242775a54782499f8320401414af7",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 9,
          "successful_calls": 9,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 9,
      "successful_calls": 9,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "434488fe8701e3af19135e318acc42ca",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 8,
      "elapsed_seconds": 131.531,
      "token_usage": {
        "prompt_tokens": 19752,
        "completion_tokens": 1777,
        "total_tokens": 21529
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 131.531,
        "reported_token_usage": {
          "prompt_tokens": 19752,
          "completion_tokens": 1777,
          "total_tokens": 21529
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 13.5101,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "d9f21071ea6df6e4db1d04a2f709598a"
          ],
          "submitted_order_ids": [
            "d9f21071ea6df6e4db1d04a2f709598a"
          ],
          "orders": [
            {
              "order_id": "d9f21071ea6df6e4db1d04a2f709598a",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 8,
          "successful_calls": 8,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 8,
      "successful_calls": 8,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "57fa52b1095d682898df7fa9d77ec043",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 16,
      "elapsed_seconds": 351.812,
      "token_usage": {
        "prompt_tokens": 37518,
        "completion_tokens": 3003,
        "total_tokens": 40521
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 351.812,
        "reported_token_usage": {
          "prompt_tokens": 37518,
          "completion_tokens": 3003,
          "total_tokens": 40521
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 8.5358,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "219069f4b05b20f21850188f54089c2c",
            "73f079675f874ac897ceb0ff87ba44c1",
            "f64298035450e84a38b26a1b2b21287d"
          ],
          "submitted_order_ids": [
            "219069f4b05b20f21850188f54089c2c",
            "73f079675f874ac897ceb0ff87ba44c1",
            "f64298035450e84a38b26a1b2b21287d"
          ],
          "orders": [
            {
              "order_id": "219069f4b05b20f21850188f54089c2c",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "73f079675f874ac897ceb0ff87ba44c1",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "f64298035450e84a38b26a1b2b21287d",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 16,
          "successful_calls": 16,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 16,
      "successful_calls": 16,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "8a91d6131c96cfd5abf66c6bd985f2f6",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 8,
      "elapsed_seconds": 111.406,
      "token_usage": {
        "prompt_tokens": 19385,
        "completion_tokens": 1709,
        "total_tokens": 21094
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 111.406,
        "reported_token_usage": {
          "prompt_tokens": 19385,
          "completion_tokens": 1709,
          "total_tokens": 21094
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.3403,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "23d446a5054153284616805e6adee0ad"
          ],
          "submitted_order_ids": [
            "23d446a5054153284616805e6adee0ad"
          ],
          "orders": [
            {
              "order_id": "23d446a5054153284616805e6adee0ad",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 8,
          "successful_calls": 8,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 8,
      "successful_calls": 8,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "cffa67df53c4fdefeabe3a84dbe67ae1",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 6,
      "tool_calls": 13,
      "elapsed_seconds": 165.266,
      "token_usage": {
        "prompt_tokens": 24820,
        "completion_tokens": 2500,
        "total_tokens": 27320
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 165.266,
        "reported_token_usage": {
          "prompt_tokens": 24820,
          "completion_tokens": 2500,
          "total_tokens": 27320
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.1271,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "03e63dfb3beb7bc87efb6ba6085df51b",
            "97e52f2a7242cfafe1eb270b8978dd9e",
            "a2fdded70acc1f7ef3bc36b434e7e934"
          ],
          "submitted_order_ids": [
            "03e63dfb3beb7bc87efb6ba6085df51b",
            "97e52f2a7242cfafe1eb270b8978dd9e",
            "a2fdded70acc1f7ef3bc36b434e7e934"
          ],
          "orders": [
            {
              "order_id": "03e63dfb3beb7bc87efb6ba6085df51b",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "97e52f2a7242cfafe1eb270b8978dd9e",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "a2fdded70acc1f7ef3bc36b434e7e934",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 13,
          "successful_calls": 13,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 13,
      "successful_calls": 13,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "bd5d5f9c3276a58df77a2419a5efad6c",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 8,
      "elapsed_seconds": 115.546,
      "token_usage": {
        "prompt_tokens": 19427,
        "completion_tokens": 1765,
        "total_tokens": 21192
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 115.546,
        "reported_token_usage": {
          "prompt_tokens": 19427,
          "completion_tokens": 1765,
          "total_tokens": 21192
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.2753,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "2a1ca3d5bd78a7bb914711f3cb46b591"
          ],
          "submitted_order_ids": [
            "2a1ca3d5bd78a7bb914711f3cb46b591"
          ],
          "orders": [
            {
              "order_id": "2a1ca3d5bd78a7bb914711f3cb46b591",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 8,
          "successful_calls": 8,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 8,
      "successful_calls": 8,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "6d55f5c4bbf5103dbba06e87cac23b9c",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 16,
      "elapsed_seconds": 177.172,
      "token_usage": {
        "prompt_tokens": 34798,
        "completion_tokens": 2596,
        "total_tokens": 37394
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 177.172,
        "reported_token_usage": {
          "prompt_tokens": 34798,
          "completion_tokens": 2596,
          "total_tokens": 37394
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.6524,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "25343818f100f1b4f35714ba55141d02",
            "461cb9ba7e3bf748ebf6f9f33658639f",
            "a81ee67fb909fa5ce8b33ef1e413248d"
          ],
          "submitted_order_ids": [
            "25343818f100f1b4f35714ba55141d02",
            "461cb9ba7e3bf748ebf6f9f33658639f",
            "a81ee67fb909fa5ce8b33ef1e413248d"
          ],
          "orders": [
            {
              "order_id": "25343818f100f1b4f35714ba55141d02",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "461cb9ba7e3bf748ebf6f9f33658639f",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "a81ee67fb909fa5ce8b33ef1e413248d",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 16,
          "successful_calls": 16,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 16,
      "successful_calls": 16,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "75216dd2720419476f3d29de0d924992",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 8,
      "elapsed_seconds": 128.844,
      "token_usage": {
        "prompt_tokens": 19798,
        "completion_tokens": 1916,
        "total_tokens": 21714
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 128.844,
        "reported_token_usage": {
          "prompt_tokens": 19798,
          "completion_tokens": 1916,
          "total_tokens": 21714
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.8707,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "5156bf77e2f89073c8a4624ae0e6d83c"
          ],
          "submitted_order_ids": [
            "5156bf77e2f89073c8a4624ae0e6d83c"
          ],
          "orders": [
            {
              "order_id": "5156bf77e2f89073c8a4624ae0e6d83c",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 8,
          "successful_calls": 8,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 8,
      "successful_calls": 8,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "8cd876aedfccd2c3e723c499c8ca29ba",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 6,
      "tool_calls": 17,
      "elapsed_seconds": 199.297,
      "token_usage": {
        "prompt_tokens": 27590,
        "completion_tokens": 3043,
        "total_tokens": 30633
      },
      "accuracy": 0.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 199.297,
        "reported_token_usage": {
          "prompt_tokens": 27590,
          "completion_tokens": 3043,
          "total_tokens": 30633
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.2687,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [
          "REFERENCE_MISMATCH"
        ],
        "scores": {
          "plan_exact_match": false,
          "field_accuracy": 0.971429,
          "matched_fields": 34,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "0c2adc3ad8983c9d94d6f2158859b515",
            "a2521df763e5225f8c3242b024c9c172",
            "f20f222751a822660640a01ba93a785d"
          ],
          "submitted_order_ids": [
            "0c2adc3ad8983c9d94d6f2158859b515",
            "a2521df763e5225f8c3242b024c9c172",
            "f20f222751a822660640a01ba93a785d"
          ],
          "orders": [
            {
              "order_id": "0c2adc3ad8983c9d94d6f2158859b515",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "a2521df763e5225f8c3242b024c9c172",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 10,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "refund_ids",
                  "expected": [],
                  "actual": [
                    "be433d30388a0f07ade485a43ec91fae"
                  ]
                }
              ]
            },
            {
              "order_id": "f20f222751a822660640a01ba93a785d",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 17,
          "successful_calls": 17,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 17,
      "successful_calls": 17,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "330a87c29959c593780eacca69429c78",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 4,
      "tool_calls": 7,
      "elapsed_seconds": 114.328,
      "token_usage": {
        "prompt_tokens": 13723,
        "completion_tokens": 1718,
        "total_tokens": 15441
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 114.328,
        "reported_token_usage": {
          "prompt_tokens": 13723,
          "completion_tokens": 1718,
          "total_tokens": 15441
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.0269,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "f54e11c44ac66e16fdb295eef1d3db8f"
          ],
          "submitted_order_ids": [
            "f54e11c44ac66e16fdb295eef1d3db8f"
          ],
          "orders": [
            {
              "order_id": "f54e11c44ac66e16fdb295eef1d3db8f",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "f18646ac434add104caf416811a73193",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 109.343,
      "token_usage": {
        "prompt_tokens": 16180,
        "completion_tokens": 1451,
        "total_tokens": 17631
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 109.343,
        "reported_token_usage": {
          "prompt_tokens": 16180,
          "completion_tokens": 1451,
          "total_tokens": 17631
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 13.2702,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "9e012c2519fc738b2de58b005cdb57d3"
          ],
          "submitted_order_ids": [
            "9e012c2519fc738b2de58b005cdb57d3"
          ],
          "orders": [
            {
              "order_id": "9e012c2519fc738b2de58b005cdb57d3",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "e77a7d0e9aa1818c036bbec6afafbcb6",
      "kind": "local_transformers",
      "stop_reason": "api_error:INVALID_LOCAL_TOOL_CALL",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 10,
      "elapsed_seconds": 81.312,
      "token_usage": {
        "prompt_tokens": 13225,
        "completion_tokens": 655,
        "total_tokens": 13880
      },
      "accuracy": 0.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 81.312,
        "reported_token_usage": {
          "prompt_tokens": 13225,
          "completion_tokens": 655,
          "total_tokens": 13880
        },
        "token_usage_complete": false,
        "reported_output_tokens_per_second": 8.0554,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": null,
        "submission_present": false,
        "submission_validated": false,
        "failure_reasons": [
          "MISSING_STRUCTURED_SUBMISSION",
          "RUN_NOT_COMPLETED"
        ],
        "scores": {
          "plan_exact_match": false,
          "field_accuracy": 0.0,
          "matched_fields": 0,
          "total_fields": 35,
          "order_coverage_exact": false,
          "expected_order_ids": [
            "5dc6c81909d385e66729a3b7abc07130",
            "c6e942b5d07954188223e9ca7380d5f9",
            "e559c5076f02a533bcbd1d0f11da7bbd"
          ],
          "submitted_order_ids": [],
          "orders": [
            {
              "order_id": "5dc6c81909d385e66729a3b7abc07130",
              "submitted": false,
              "exact_match": false,
              "matched_fields": 0,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "expected_cents",
                  "expected": 15902,
                  "actual": null
                },
                {
                  "field": "received_cents",
                  "expected": 15902,
                  "actual": null
                },
                {
                  "field": "refunded_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_cents",
                  "expected": 15902,
                  "actual": null
                },
                {
                  "field": "collection_gap_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_vs_original_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "receipt_ids",
                  "expected": [
                    "ccc3e96f38b80d65f875dc51423fcad7"
                  ],
                  "actual": null
                },
                {
                  "field": "refund_ids",
                  "expected": [],
                  "actual": null
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [],
                  "actual": null
                },
                {
                  "field": "review",
                  "expected": false,
                  "actual": null
                }
              ]
            },
            {
              "order_id": "c6e942b5d07954188223e9ca7380d5f9",
              "submitted": false,
              "exact_match": false,
              "matched_fields": 0,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "expected_cents",
                  "expected": 8641,
                  "actual": null
                },
                {
                  "field": "received_cents",
                  "expected": 8641,
                  "actual": null
                },
                {
                  "field": "refunded_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_cents",
                  "expected": 8641,
                  "actual": null
                },
                {
                  "field": "collection_gap_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_vs_original_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "receipt_ids",
                  "expected": [
                    "0e8d7777a4afa12c3effc116119129f7"
                  ],
                  "actual": null
                },
                {
                  "field": "refund_ids",
                  "expected": [],
                  "actual": null
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [],
                  "actual": null
                },
                {
                  "field": "review",
                  "expected": false,
                  "actual": null
                }
              ]
            },
            {
              "order_id": "e559c5076f02a533bcbd1d0f11da7bbd",
              "submitted": false,
              "exact_match": false,
              "matched_fields": 0,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "expected_cents",
                  "expected": 10757,
                  "actual": null
                },
                {
                  "field": "received_cents",
                  "expected": 10757,
                  "actual": null
                },
                {
                  "field": "refunded_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "pending_refund_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_cents",
                  "expected": 10757,
                  "actual": null
                },
                {
                  "field": "collection_gap_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "net_vs_original_cents",
                  "expected": 0,
                  "actual": null
                },
                {
                  "field": "receipt_ids",
                  "expected": [
                    "6250ae32933a1a32402ca983fdbb2d47"
                  ],
                  "actual": null
                },
                {
                  "field": "refund_ids",
                  "expected": [],
                  "actual": null
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [],
                  "actual": null
                },
                {
                  "field": "review",
                  "expected": false,
                  "actual": null
                }
              ]
            }
          ],
          "unallocated_exact": false,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": null
        },
        "tool_metrics": {
          "executed_calls": 10,
          "successful_calls": 10,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 0,
          "last_validation_valid": null,
          "validation_passed": false
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 10,
      "successful_calls": 10,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 0,
      "last_validation_valid": null,
      "validation_passed": false
    },
    {
      "task_id": "74a7fa70d9396ddf3d5ac116e84017da",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 12,
      "tool_calls": 14,
      "elapsed_seconds": 455.063,
      "token_usage": {
        "prompt_tokens": 55964,
        "completion_tokens": 4169,
        "total_tokens": 60133
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 455.063,
        "reported_token_usage": {
          "prompt_tokens": 55964,
          "completion_tokens": 4169,
          "total_tokens": 60133
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 9.1614,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "cb2cf2f39f97ade4af52d72b30957af7"
          ],
          "submitted_order_ids": [
            "cb2cf2f39f97ade4af52d72b30957af7"
          ],
          "orders": [
            {
              "order_id": "cb2cf2f39f97ade4af52d72b30957af7",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [
            "76af93852df83383d010ed925c59f52e",
            "c3cd5786d2d69f4fb27d19cd0d0600ac"
          ],
          "submitted_unallocated_transaction_ids": [
            "76af93852df83383d010ed925c59f52e",
            "c3cd5786d2d69f4fb27d19cd0d0600ac"
          ]
        },
        "tool_metrics": {
          "executed_calls": 14,
          "successful_calls": 13,
          "tool_errors": 1,
          "tool_success_rate": 0.928571,
          "tool_error_codes": {
            "TRANSACTION_UNAVAILABLE": 1
          },
          "validation_calls": 6,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 14,
      "successful_calls": 13,
      "tool_errors": 1,
      "tool_success_rate": 0.928571,
      "tool_error_codes": {
        "TRANSACTION_UNAVAILABLE": 1
      },
      "validation_calls": 6,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "c4f31b0cd50d13bde1a9b4eb712008dc",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 6,
      "tool_calls": 13,
      "elapsed_seconds": 175.297,
      "token_usage": {
        "prompt_tokens": 26507,
        "completion_tokens": 2674,
        "total_tokens": 29181
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 175.297,
        "reported_token_usage": {
          "prompt_tokens": 26507,
          "completion_tokens": 2674,
          "total_tokens": 29181
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.2541,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "777491dbae329fbbac02b42eaba28ca1",
            "beb5c901d6610032752ae032a995b2c1",
            "ec56081b18edddf8846064c7947cf6df"
          ],
          "submitted_order_ids": [
            "777491dbae329fbbac02b42eaba28ca1",
            "beb5c901d6610032752ae032a995b2c1",
            "ec56081b18edddf8846064c7947cf6df"
          ],
          "orders": [
            {
              "order_id": "777491dbae329fbbac02b42eaba28ca1",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "beb5c901d6610032752ae032a995b2c1",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "ec56081b18edddf8846064c7947cf6df",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 13,
          "successful_calls": 13,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 13,
      "successful_calls": 13,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "30a7a37087ff15f5fc67b95c6eaba71e",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 9,
      "elapsed_seconds": 165.656,
      "token_usage": {
        "prompt_tokens": 21400,
        "completion_tokens": 1986,
        "total_tokens": 23386
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 165.656,
        "reported_token_usage": {
          "prompt_tokens": 21400,
          "completion_tokens": 1986,
          "total_tokens": 23386
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 11.9887,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "fb99b43dfe70fcc3e93a87748bd4a508"
          ],
          "submitted_order_ids": [
            "fb99b43dfe70fcc3e93a87748bd4a508"
          ],
          "orders": [
            {
              "order_id": "fb99b43dfe70fcc3e93a87748bd4a508",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 9,
          "successful_calls": 9,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 9,
      "successful_calls": 9,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "1e9c2bdb06a0d03adfc9f4a70b9819b6",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 8,
      "tool_calls": 17,
      "elapsed_seconds": 216.75,
      "token_usage": {
        "prompt_tokens": 42330,
        "completion_tokens": 3149,
        "total_tokens": 45479
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 216.75,
        "reported_token_usage": {
          "prompt_tokens": 42330,
          "completion_tokens": 3149,
          "total_tokens": 45479
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.5283,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "82c239b7e22c405455045158a40e6ac4",
            "9a490fae11ab66e7dfeb3d043c789989",
            "f7d2b681af640a2dabded625da66f2cd"
          ],
          "submitted_order_ids": [
            "82c239b7e22c405455045158a40e6ac4",
            "9a490fae11ab66e7dfeb3d043c789989",
            "f7d2b681af640a2dabded625da66f2cd"
          ],
          "orders": [
            {
              "order_id": "82c239b7e22c405455045158a40e6ac4",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "9a490fae11ab66e7dfeb3d043c789989",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "f7d2b681af640a2dabded625da66f2cd",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 17,
          "successful_calls": 17,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 17,
      "successful_calls": 17,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "d06f45da76c85fcfc23c4e286e2e14d6",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 95.437,
      "token_usage": {
        "prompt_tokens": 16198,
        "completion_tokens": 1446,
        "total_tokens": 17644
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 95.437,
        "reported_token_usage": {
          "prompt_tokens": 16198,
          "completion_tokens": 1446,
          "total_tokens": 17644
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.1514,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "d055c81580fd81094255ab1b3a3ead2d"
          ],
          "submitted_order_ids": [
            "d055c81580fd81094255ab1b3a3ead2d"
          ],
          "orders": [
            {
              "order_id": "d055c81580fd81094255ab1b3a3ead2d",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "d2b82257bd75cfa1b5ff7e950720c472",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 6,
      "tool_calls": 14,
      "elapsed_seconds": 202.219,
      "token_usage": {
        "prompt_tokens": 26323,
        "completion_tokens": 3027,
        "total_tokens": 29350
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 202.219,
        "reported_token_usage": {
          "prompt_tokens": 26323,
          "completion_tokens": 3027,
          "total_tokens": 29350
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.9689,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "27da256dcbf3fde208e977b90f00ace4",
            "4516123a1e1a40f07f357d4a231438b3",
            "9752df65a5356741e6dcfb11b33f5ef8"
          ],
          "submitted_order_ids": [
            "27da256dcbf3fde208e977b90f00ace4",
            "4516123a1e1a40f07f357d4a231438b3",
            "9752df65a5356741e6dcfb11b33f5ef8"
          ],
          "orders": [
            {
              "order_id": "27da256dcbf3fde208e977b90f00ace4",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "4516123a1e1a40f07f357d4a231438b3",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "9752df65a5356741e6dcfb11b33f5ef8",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 14,
          "successful_calls": 14,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 14,
      "successful_calls": 14,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "8edf039760facb291bb29f04aa0bc78d",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 8,
      "elapsed_seconds": 115.844,
      "token_usage": {
        "prompt_tokens": 19472,
        "completion_tokens": 1766,
        "total_tokens": 21238
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 115.844,
        "reported_token_usage": {
          "prompt_tokens": 19472,
          "completion_tokens": 1766,
          "total_tokens": 21238
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.2446,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "c9a0e4198b4331fba206c47367d14985"
          ],
          "submitted_order_ids": [
            "c9a0e4198b4331fba206c47367d14985"
          ],
          "orders": [
            {
              "order_id": "c9a0e4198b4331fba206c47367d14985",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 8,
          "successful_calls": 8,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 8,
      "successful_calls": 8,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "01b486c3b0d11490d9b3d0369b87ebd4",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 6,
      "tool_calls": 10,
      "elapsed_seconds": 171.891,
      "token_usage": {
        "prompt_tokens": 24418,
        "completion_tokens": 1834,
        "total_tokens": 26252
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 171.891,
        "reported_token_usage": {
          "prompt_tokens": 24418,
          "completion_tokens": 1834,
          "total_tokens": 26252
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 10.6696,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "af5129b6e8a55a0eecdc2fc1d6b123f5"
          ],
          "submitted_order_ids": [
            "af5129b6e8a55a0eecdc2fc1d6b123f5"
          ],
          "orders": [
            {
              "order_id": "af5129b6e8a55a0eecdc2fc1d6b123f5",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 10,
          "successful_calls": 10,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 10,
      "successful_calls": 10,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "04e52fd7f0d95f9b37f1bc9759c00f0d",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 6,
      "tool_calls": 12,
      "elapsed_seconds": 144.281,
      "token_usage": {
        "prompt_tokens": 25651,
        "completion_tokens": 2179,
        "total_tokens": 27830
      },
      "accuracy": 0.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 144.281,
        "reported_token_usage": {
          "prompt_tokens": 25651,
          "completion_tokens": 2179,
          "total_tokens": 27830
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.1025,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [
          "REFERENCE_MISMATCH"
        ],
        "scores": {
          "plan_exact_match": false,
          "field_accuracy": 0.971429,
          "matched_fields": 34,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "240e00887dd032bf5547aa45017f01ca",
            "a2d4648245eef6c901ad5ef01bd05776",
            "d2fd0fc81f4bb24f895babec3940441c"
          ],
          "submitted_order_ids": [
            "240e00887dd032bf5547aa45017f01ca",
            "a2d4648245eef6c901ad5ef01bd05776",
            "d2fd0fc81f4bb24f895babec3940441c"
          ],
          "orders": [
            {
              "order_id": "240e00887dd032bf5547aa45017f01ca",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "a2d4648245eef6c901ad5ef01bd05776",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 10,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "refund_ids",
                  "expected": [],
                  "actual": [
                    "f5dd34f5498eed376ebe67b0bee0d5bd"
                  ]
                }
              ]
            },
            {
              "order_id": "d2fd0fc81f4bb24f895babec3940441c",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 12,
          "successful_calls": 12,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 12,
      "successful_calls": 12,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "77d7162fc3232d686b084d11504819d3",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 93.0,
      "token_usage": {
        "prompt_tokens": 16336,
        "completion_tokens": 1410,
        "total_tokens": 17746
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 93.0,
        "reported_token_usage": {
          "prompt_tokens": 16336,
          "completion_tokens": 1410,
          "total_tokens": 17746
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.1613,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "86dd9fde7d21c71a9f37fc9c5605d582"
          ],
          "submitted_order_ids": [
            "86dd9fde7d21c71a9f37fc9c5605d582"
          ],
          "orders": [
            {
              "order_id": "86dd9fde7d21c71a9f37fc9c5605d582",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "12a128e47de3108008b89af120c4d872",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 16,
      "elapsed_seconds": 185.954,
      "token_usage": {
        "prompt_tokens": 34829,
        "completion_tokens": 2711,
        "total_tokens": 37540
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 185.954,
        "reported_token_usage": {
          "prompt_tokens": 34829,
          "completion_tokens": 2711,
          "total_tokens": 37540
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.5789,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "5220db424c855f3dccddf8e697404b3d",
            "6b3deaae63b5c952d0b6b49780f3cb1e",
            "b1016181b88640c419fbaa7552d84f19"
          ],
          "submitted_order_ids": [
            "5220db424c855f3dccddf8e697404b3d",
            "6b3deaae63b5c952d0b6b49780f3cb1e",
            "b1016181b88640c419fbaa7552d84f19"
          ],
          "orders": [
            {
              "order_id": "5220db424c855f3dccddf8e697404b3d",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "6b3deaae63b5c952d0b6b49780f3cb1e",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "b1016181b88640c419fbaa7552d84f19",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 16,
          "successful_calls": 16,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 16,
      "successful_calls": 16,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "6f4bb6548af752085cd0d16ac602d440",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 10,
      "elapsed_seconds": 121.766,
      "token_usage": {
        "prompt_tokens": 23576,
        "completion_tokens": 1633,
        "total_tokens": 25209
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 121.766,
        "reported_token_usage": {
          "prompt_tokens": 23576,
          "completion_tokens": 1633,
          "total_tokens": 25209
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 13.411,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "d913c273e334e70a8087b7b45919b612"
          ],
          "submitted_order_ids": [
            "d913c273e334e70a8087b7b45919b612"
          ],
          "orders": [
            {
              "order_id": "d913c273e334e70a8087b7b45919b612",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 10,
          "successful_calls": 10,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 10,
      "successful_calls": 10,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "73345cbf2c62fcbde7e5ebfc212ad29f",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 16,
      "elapsed_seconds": 186.047,
      "token_usage": {
        "prompt_tokens": 36865,
        "completion_tokens": 2730,
        "total_tokens": 39595
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 186.047,
        "reported_token_usage": {
          "prompt_tokens": 36865,
          "completion_tokens": 2730,
          "total_tokens": 39595
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.6737,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "600b5b458dee67f0939aa87f1a12002a",
            "ae0bf20391ea71adfe11412ec3c115dd",
            "cc7650e043b6c851a1df8010c94271b5"
          ],
          "submitted_order_ids": [
            "600b5b458dee67f0939aa87f1a12002a",
            "ae0bf20391ea71adfe11412ec3c115dd",
            "cc7650e043b6c851a1df8010c94271b5"
          ],
          "orders": [
            {
              "order_id": "600b5b458dee67f0939aa87f1a12002a",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "ae0bf20391ea71adfe11412ec3c115dd",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "cc7650e043b6c851a1df8010c94271b5",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 16,
          "successful_calls": 16,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 16,
      "successful_calls": 16,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "68296c053f8f16b2ad8a6d0f86b3c06a",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 10,
      "elapsed_seconds": 123.359,
      "token_usage": {
        "prompt_tokens": 20824,
        "completion_tokens": 1878,
        "total_tokens": 22702
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 123.359,
        "reported_token_usage": {
          "prompt_tokens": 20824,
          "completion_tokens": 1878,
          "total_tokens": 22702
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.2239,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "4527d0527f8b6c29babf732ef029aa9d"
          ],
          "submitted_order_ids": [
            "4527d0527f8b6c29babf732ef029aa9d"
          ],
          "orders": [
            {
              "order_id": "4527d0527f8b6c29babf732ef029aa9d",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 10,
          "successful_calls": 10,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 10,
      "successful_calls": 10,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "d2382b88ade3ed723fda39ea95ad50f5",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 6,
      "tool_calls": 15,
      "elapsed_seconds": 222.719,
      "token_usage": {
        "prompt_tokens": 27592,
        "completion_tokens": 3350,
        "total_tokens": 30942
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 222.719,
        "reported_token_usage": {
          "prompt_tokens": 27592,
          "completion_tokens": 3350,
          "total_tokens": 30942
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.0414,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "5a6dcd66c8fd4f0aee2f12ee9f68ac33",
            "6acc43d1ce0c21bd1cd43e99f95f20ce",
            "dfe6aa2032a1365832760c3bcf47decc"
          ],
          "submitted_order_ids": [
            "5a6dcd66c8fd4f0aee2f12ee9f68ac33",
            "6acc43d1ce0c21bd1cd43e99f95f20ce",
            "dfe6aa2032a1365832760c3bcf47decc"
          ],
          "orders": [
            {
              "order_id": "5a6dcd66c8fd4f0aee2f12ee9f68ac33",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "6acc43d1ce0c21bd1cd43e99f95f20ce",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "dfe6aa2032a1365832760c3bcf47decc",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 15,
          "successful_calls": 15,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 15,
      "successful_calls": 15,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "4ac9079cd1a9a6e4f188c19fbab1a43a",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 8,
      "tool_calls": 13,
      "elapsed_seconds": 172.86,
      "token_usage": {
        "prompt_tokens": 27575,
        "completion_tokens": 2044,
        "total_tokens": 29619
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 172.86,
        "reported_token_usage": {
          "prompt_tokens": 27575,
          "completion_tokens": 2044,
          "total_tokens": 29619
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 11.8246,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "1a87fc93a7491119fdc87820469fc230"
          ],
          "submitted_order_ids": [
            "1a87fc93a7491119fdc87820469fc230"
          ],
          "orders": [
            {
              "order_id": "1a87fc93a7491119fdc87820469fc230",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [
            "6b9384801d2c2bb580135e4ca91a2121",
            "dc11da847416b81571f9bce3976613bc"
          ],
          "submitted_unallocated_transaction_ids": [
            "dc11da847416b81571f9bce3976613bc",
            "6b9384801d2c2bb580135e4ca91a2121"
          ]
        },
        "tool_metrics": {
          "executed_calls": 13,
          "successful_calls": 11,
          "tool_errors": 2,
          "tool_success_rate": 0.846154,
          "tool_error_codes": {
            "TRANSACTION_UNAVAILABLE": 2
          },
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 13,
      "successful_calls": 11,
      "tool_errors": 2,
      "tool_success_rate": 0.846154,
      "tool_error_codes": {
        "TRANSACTION_UNAVAILABLE": 2
      },
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "a7e6681e1d9210bd8266050c2521dfda",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 100.609,
      "token_usage": {
        "prompt_tokens": 16089,
        "completion_tokens": 1338,
        "total_tokens": 17427
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 100.609,
        "reported_token_usage": {
          "prompt_tokens": 16089,
          "completion_tokens": 1338,
          "total_tokens": 17427
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 13.299,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "0a140a714da19dab82b4e7495e21de60"
          ],
          "submitted_order_ids": [
            "0a140a714da19dab82b4e7495e21de60"
          ],
          "orders": [
            {
              "order_id": "0a140a714da19dab82b4e7495e21de60",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "fb0a91987e06dd6996b831fc7a3d9ed1",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 14,
      "elapsed_seconds": 191.687,
      "token_usage": {
        "prompt_tokens": 32746,
        "completion_tokens": 2851,
        "total_tokens": 35597
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 191.687,
        "reported_token_usage": {
          "prompt_tokens": 32746,
          "completion_tokens": 2851,
          "total_tokens": 35597
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.8732,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "6e5fcbdfe71bcf65b74fa8f2e108a66b",
            "9e146c0567bc5079e21c5e93f5ce1465",
            "b5b3a42856257c544cfc6e0f25422f49"
          ],
          "submitted_order_ids": [
            "6e5fcbdfe71bcf65b74fa8f2e108a66b",
            "9e146c0567bc5079e21c5e93f5ce1465",
            "b5b3a42856257c544cfc6e0f25422f49"
          ],
          "orders": [
            {
              "order_id": "6e5fcbdfe71bcf65b74fa8f2e108a66b",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "9e146c0567bc5079e21c5e93f5ce1465",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "b5b3a42856257c544cfc6e0f25422f49",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 14,
          "successful_calls": 14,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 14,
      "successful_calls": 14,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "035929229afc58f1cf56283b97daecbd",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 100.281,
      "token_usage": {
        "prompt_tokens": 16273,
        "completion_tokens": 1497,
        "total_tokens": 17770
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 100.281,
        "reported_token_usage": {
          "prompt_tokens": 16273,
          "completion_tokens": 1497,
          "total_tokens": 17770
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.9281,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "cb41f218d36fd060d43afa76536cdc65"
          ],
          "submitted_order_ids": [
            "cb41f218d36fd060d43afa76536cdc65"
          ],
          "orders": [
            {
              "order_id": "cb41f218d36fd060d43afa76536cdc65",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "fe24f5375fed04e7472a53d33c16a262",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 13,
      "elapsed_seconds": 186.219,
      "token_usage": {
        "prompt_tokens": 30983,
        "completion_tokens": 2822,
        "total_tokens": 33805
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 186.219,
        "reported_token_usage": {
          "prompt_tokens": 30983,
          "completion_tokens": 2822,
          "total_tokens": 33805
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.1542,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "1460e8ae18cb7b2df4a7a32ea1e2db4c",
            "5001b17327c1070c10b24a596a08dbe5",
            "c786c5b39afb79226a6e795f379ca454"
          ],
          "submitted_order_ids": [
            "1460e8ae18cb7b2df4a7a32ea1e2db4c",
            "5001b17327c1070c10b24a596a08dbe5",
            "c786c5b39afb79226a6e795f379ca454"
          ],
          "orders": [
            {
              "order_id": "1460e8ae18cb7b2df4a7a32ea1e2db4c",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "5001b17327c1070c10b24a596a08dbe5",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "c786c5b39afb79226a6e795f379ca454",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 13,
          "successful_calls": 13,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 13,
      "successful_calls": 13,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "ebe4143e309a9a9038e50351c7ab085c",
      "kind": "local_transformers",
      "stop_reason": "decision_budget",
      "model_connected": true,
      "decisions": 12,
      "tool_calls": 15,
      "elapsed_seconds": 187.328,
      "token_usage": {
        "prompt_tokens": 72410,
        "completion_tokens": 2467,
        "total_tokens": 74877
      },
      "accuracy": 0.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 187.328,
        "reported_token_usage": {
          "prompt_tokens": 72410,
          "completion_tokens": 2467,
          "total_tokens": 74877
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 13.1694,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": false,
        "failure_reasons": [
          "REFERENCE_MISMATCH",
          "RUN_NOT_COMPLETED"
        ],
        "scores": {
          "plan_exact_match": false,
          "field_accuracy": 0.846154,
          "matched_fields": 11,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "ac2a107794046da089c19e04a1b40694"
          ],
          "submitted_order_ids": [
            "ac2a107794046da089c19e04a1b40694"
          ],
          "orders": [
            {
              "order_id": "ac2a107794046da089c19e04a1b40694",
              "submitted": true,
              "exact_match": false,
              "matched_fields": 9,
              "total_fields": 11,
              "mismatches": [
                {
                  "field": "pending_refund_cents",
                  "expected": 1974,
                  "actual": 0
                },
                {
                  "field": "pending_refund_ids",
                  "expected": [
                    "152580637a3328cbafb6879244a03a36"
                  ],
                  "actual": [
                    "152580637a3328cbafb6879244a03a36"
                  ]
                }
              ]
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 15,
          "successful_calls": 15,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 4,
          "last_validation_valid": false,
          "validation_passed": false
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 15,
      "successful_calls": 15,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 4,
      "last_validation_valid": false,
      "validation_passed": false
    },
    {
      "task_id": "6ae2b64ff8bae46b5b50aa337ff5fcd2",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 14,
      "elapsed_seconds": 180.438,
      "token_usage": {
        "prompt_tokens": 32498,
        "completion_tokens": 2676,
        "total_tokens": 35174
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 180.438,
        "reported_token_usage": {
          "prompt_tokens": 32498,
          "completion_tokens": 2676,
          "total_tokens": 35174
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.8306,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "442cd61d5182798d5c560bed001a7128",
            "6b528198aa9546088698af126dd556a8",
            "eb726c42f6975e880d18f40e0d9c6d58"
          ],
          "submitted_order_ids": [
            "442cd61d5182798d5c560bed001a7128",
            "6b528198aa9546088698af126dd556a8",
            "eb726c42f6975e880d18f40e0d9c6d58"
          ],
          "orders": [
            {
              "order_id": "442cd61d5182798d5c560bed001a7128",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "6b528198aa9546088698af126dd556a8",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "eb726c42f6975e880d18f40e0d9c6d58",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 14,
          "successful_calls": 14,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 14,
      "successful_calls": 14,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "d270f3bb50f36763edbe7164838994a0",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 94.641,
      "token_usage": {
        "prompt_tokens": 16315,
        "completion_tokens": 1449,
        "total_tokens": 17764
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 94.641,
        "reported_token_usage": {
          "prompt_tokens": 16315,
          "completion_tokens": 1449,
          "total_tokens": 17764
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.3105,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "bb672c3b97c843e1a9bc27d80c3485f7"
          ],
          "submitted_order_ids": [
            "bb672c3b97c843e1a9bc27d80c3485f7"
          ],
          "orders": [
            {
              "order_id": "bb672c3b97c843e1a9bc27d80c3485f7",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "c30f0286048da88d1ed30e915fb97033",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 10,
      "tool_calls": 19,
      "elapsed_seconds": 400.093,
      "token_usage": {
        "prompt_tokens": 59160,
        "completion_tokens": 4475,
        "total_tokens": 63635
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 400.093,
        "reported_token_usage": {
          "prompt_tokens": 59160,
          "completion_tokens": 4475,
          "total_tokens": 63635
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 11.1849,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "05568981f684dbdfdbd94387197f09db",
            "12a0a5009450b47b3c0ff605f4ef7d76",
            "4fee26deba424ec67c7ee805f46e67f6"
          ],
          "submitted_order_ids": [
            "05568981f684dbdfdbd94387197f09db",
            "12a0a5009450b47b3c0ff605f4ef7d76",
            "4fee26deba424ec67c7ee805f46e67f6"
          ],
          "orders": [
            {
              "order_id": "05568981f684dbdfdbd94387197f09db",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "12a0a5009450b47b3c0ff605f4ef7d76",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "4fee26deba424ec67c7ee805f46e67f6",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 19,
          "successful_calls": 19,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 4,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 19,
      "successful_calls": 19,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 4,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "eb9a2829dc13548b19b940cb0ae39d0e",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 89.125,
      "token_usage": {
        "prompt_tokens": 16200,
        "completion_tokens": 1355,
        "total_tokens": 17555
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 89.125,
        "reported_token_usage": {
          "prompt_tokens": 16200,
          "completion_tokens": 1355,
          "total_tokens": 17555
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.2034,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "146173207a53ffefaf12936fa1f12251"
          ],
          "submitted_order_ids": [
            "146173207a53ffefaf12936fa1f12251"
          ],
          "orders": [
            {
              "order_id": "146173207a53ffefaf12936fa1f12251",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "884760a57d04feae53a54d836898f65f",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 4,
      "tool_calls": 8,
      "elapsed_seconds": 119.625,
      "token_usage": {
        "prompt_tokens": 15115,
        "completion_tokens": 1802,
        "total_tokens": 16917
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 119.625,
        "reported_token_usage": {
          "prompt_tokens": 15115,
          "completion_tokens": 1802,
          "total_tokens": 16917
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.0637,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "d26be179d31afe33cbeda59a63e572e7"
          ],
          "submitted_order_ids": [
            "d26be179d31afe33cbeda59a63e572e7"
          ],
          "orders": [
            {
              "order_id": "d26be179d31afe33cbeda59a63e572e7",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 8,
          "successful_calls": 8,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 8,
      "successful_calls": 8,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "4c77bf5bb2f45b005286192ffad584f0",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 18,
      "elapsed_seconds": 417.094,
      "token_usage": {
        "prompt_tokens": 40802,
        "completion_tokens": 3120,
        "total_tokens": 43922
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 417.094,
        "reported_token_usage": {
          "prompt_tokens": 40802,
          "completion_tokens": 3120,
          "total_tokens": 43922
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 7.4803,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "9c7bbd41dbcd97b7a5f011ac0e9ee4af",
            "a603abe457ff9c944ee0560d19a300af",
            "e506b6f49fdafa04ec3db04a81946ff0"
          ],
          "submitted_order_ids": [
            "9c7bbd41dbcd97b7a5f011ac0e9ee4af",
            "a603abe457ff9c944ee0560d19a300af",
            "e506b6f49fdafa04ec3db04a81946ff0"
          ],
          "orders": [
            {
              "order_id": "9c7bbd41dbcd97b7a5f011ac0e9ee4af",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "a603abe457ff9c944ee0560d19a300af",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "e506b6f49fdafa04ec3db04a81946ff0",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 18,
          "successful_calls": 18,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 18,
      "successful_calls": 18,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "e4687b3effc9622e2070c12b75a65212",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 5,
      "tool_calls": 7,
      "elapsed_seconds": 107.796,
      "token_usage": {
        "prompt_tokens": 17928,
        "completion_tokens": 1657,
        "total_tokens": 19585
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 107.796,
        "reported_token_usage": {
          "prompt_tokens": 17928,
          "completion_tokens": 1657,
          "total_tokens": 19585
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 15.3716,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "e22985eca9017c22e75feca100883540"
          ],
          "submitted_order_ids": [
            "e22985eca9017c22e75feca100883540"
          ],
          "orders": [
            {
              "order_id": "e22985eca9017c22e75feca100883540",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 7,
          "successful_calls": 7,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "boundary",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 7,
      "successful_calls": 7,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "7ceb1db6f097025c0d80ec6faff76a88",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 7,
      "tool_calls": 16,
      "elapsed_seconds": 196.031,
      "token_usage": {
        "prompt_tokens": 34875,
        "completion_tokens": 2889,
        "total_tokens": 37764
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 196.031,
        "reported_token_usage": {
          "prompt_tokens": 34875,
          "completion_tokens": 2889,
          "total_tokens": 37764
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.7375,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 35,
          "total_fields": 35,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "5409dcaf72eb5aabb706c90e61015a66",
            "59c22ae71b1673a5f0c6bb138645789d",
            "b4b3b4466fcbf99080909ff614905607"
          ],
          "submitted_order_ids": [
            "5409dcaf72eb5aabb706c90e61015a66",
            "59c22ae71b1673a5f0c6bb138645789d",
            "b4b3b4466fcbf99080909ff614905607"
          ],
          "orders": [
            {
              "order_id": "5409dcaf72eb5aabb706c90e61015a66",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "59c22ae71b1673a5f0c6bb138645789d",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            },
            {
              "order_id": "b4b3b4466fcbf99080909ff614905607",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 16,
          "successful_calls": 16,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "basic",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 16,
      "successful_calls": 16,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    },
    {
      "task_id": "71bf919b9f8768e6932b17b6233317c3",
      "kind": "local_transformers",
      "stop_reason": "completed",
      "model_connected": true,
      "decisions": 6,
      "tool_calls": 9,
      "elapsed_seconds": 117.297,
      "token_usage": {
        "prompt_tokens": 24370,
        "completion_tokens": 1742,
        "total_tokens": 26112
      },
      "accuracy": 1.0,
      "cost": {
        "mode": "local_transformers",
        "currency": "USD",
        "elapsed_seconds": 117.297,
        "reported_token_usage": {
          "prompt_tokens": 24370,
          "completion_tokens": 1742,
          "total_tokens": 26112
        },
        "token_usage_complete": true,
        "reported_output_tokens_per_second": 14.8512,
        "api_fee": 0.0,
        "compute_fee_estimate": null,
        "compute_fee_status": "not_configured",
        "scope": "elapsed含预填充、生成、工具执行与图调度，不含模型加载和评分；速度为端到端输出吞吐。本地API费用为0不代表硬件和电费为0；未测量实际电费。",
        "api_fee_status": "local_no_api"
      },
      "evaluation": {
        "status": "scored",
        "grading_version": "structured-plan-exact-v1",
        "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
        "submission_source": "final_json",
        "submission_present": true,
        "submission_validated": true,
        "failure_reasons": [],
        "scores": {
          "plan_exact_match": true,
          "field_accuracy": 1.0,
          "matched_fields": 13,
          "total_fields": 13,
          "order_coverage_exact": true,
          "expected_order_ids": [
            "6ec35ea1eb047624fb828389a8c09c88"
          ],
          "submitted_order_ids": [
            "6ec35ea1eb047624fb828389a8c09c88"
          ],
          "orders": [
            {
              "order_id": "6ec35ea1eb047624fb828389a8c09c88",
              "submitted": true,
              "exact_match": true,
              "matched_fields": 11,
              "total_fields": 11,
              "mismatches": []
            }
          ],
          "unallocated_exact": true,
          "expected_unallocated_transaction_ids": [],
          "submitted_unallocated_transaction_ids": []
        },
        "tool_metrics": {
          "executed_calls": 9,
          "successful_calls": 9,
          "tool_errors": 0,
          "tool_success_rate": 1.0,
          "tool_error_codes": {},
          "validation_calls": 1,
          "last_validation_valid": true,
          "validation_passed": true
        },
        "reference": {
          "split": "val",
          "category": "cross_tool",
          "rule_version": "brl-reconciliation-v1",
          "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
        },
        "submission_contract_requested": true,
        "post_run_only": true,
        "natural_language_report_scored": false
      },
      "recorded_trace_incomplete": null,
      "executed_calls": 9,
      "successful_calls": 9,
      "tool_errors": 0,
      "tool_success_rate": 1.0,
      "tool_error_codes": {},
      "validation_calls": 1,
      "last_validation_valid": true,
      "validation_passed": true
    }
  ],
  "tool_validated_tasks": 46,
  "local_model": {
    "model": "Qwen/Qwen3-4B-Instruct-2507",
    "model_dir": "D:\\All_ws\\LM_Theory_Practice\\End_project\\models\\Qwen3-4B-Instruct-2507",
    "quantization": "NF4 double quantization",
    "compute_dtype": "bfloat16",
    "gpu": "NVIDIA GeForce RTX 4060 Laptop GPU",
    "temperature": 0,
    "torch_version": "2.5.0+cu118",
    "cuda_version": "11.8",
    "cpu_threads": 4,
    "max_context": 16384,
    "max_new_tokens": 2048,
    "peak_allocated_mib": 4968.59,
    "profile": "sft",
    "adapter_dir": "D:\\All_ws\\LM_Theory_Practice\\End_project\\artifacts\\sft_qwen3_4b_20261128_run1\\adapter",
    "adapter_sha256": "e830fb47dede9cb91708625554446335026967d933073abe1661ce2929435b6c",
    "training_purpose": "sft",
    "trained_weights_verified": true
  },
  "split": "val",
  "requested_tasks": 50,
  "run_progress": {
    "phase": "finished",
    "requested_tasks": 50,
    "processed_tasks": 50
  },
  "model_cleanup": {
    "status": "closed",
    "allocated_after_close_mib": 8.13
  }
}
```


## 21c3d4e5a0614191e11d55713232e4db 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "10d0be9599be29de40b12d3207365a1e"
    ],
    "submitted_order_ids": [
      "10d0be9599be29de40b12d3207365a1e"
    ],
    "orders": [
      {
        "order_id": "10d0be9599be29de40b12d3207365a1e",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## bf813189fc6640c45b548696cc9b4219 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "last_validation_call",
  "submission_present": true,
  "submission_validated": false,
  "failure_reasons": [
    "REFERENCE_MISMATCH",
    "RUN_NOT_COMPLETED"
  ],
  "scores": {
    "plan_exact_match": false,
    "field_accuracy": 0.314286,
    "matched_fields": 11,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "04399bab7aacceedb34e72ef4235236b",
      "bfa04e0466136d37c1d991c5f9cec359",
      "fefe384c5a9d630915a85cd9829481be"
    ],
    "submitted_order_ids": [
      "04399bab7aacceedb34e72ef4235236b",
      "bfa04e0466136d37c1d991c5f9cec359",
      "fefe384c5a9d630915a85cd9829481be"
    ],
    "orders": [
      {
        "order_id": "04399bab7aacceedb34e72ef4235236b",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 3,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "expected_cents",
            "expected": 15730,
            "actual": null
          },
          {
            "field": "received_cents",
            "expected": 15730,
            "actual": null
          },
          {
            "field": "refunded_cents",
            "expected": 5243,
            "actual": null
          },
          {
            "field": "pending_refund_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_cents",
            "expected": 10487,
            "actual": null
          },
          {
            "field": "collection_gap_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_vs_original_cents",
            "expected": 5243,
            "actual": null
          },
          {
            "field": "pending_refund_ids",
            "expected": [],
            "actual": null
          }
        ]
      },
      {
        "order_id": "bfa04e0466136d37c1d991c5f9cec359",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 3,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "expected_cents",
            "expected": 15791,
            "actual": null
          },
          {
            "field": "received_cents",
            "expected": 15791,
            "actual": null
          },
          {
            "field": "refunded_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_cents",
            "expected": 15791,
            "actual": null
          },
          {
            "field": "collection_gap_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_vs_original_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_ids",
            "expected": [],
            "actual": null
          }
        ]
      },
      {
        "order_id": "fefe384c5a9d630915a85cd9829481be",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 3,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "expected_cents",
            "expected": 12826,
            "actual": null
          },
          {
            "field": "received_cents",
            "expected": 12826,
            "actual": null
          },
          {
            "field": "refunded_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_cents",
            "expected": 12826,
            "actual": null
          },
          {
            "field": "collection_gap_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_vs_original_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_ids",
            "expected": [],
            "actual": null
          }
        ]
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 14,
    "successful_calls": 14,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## ed909817f48b358af93551a9f0c7751a 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "61aa1eb4f2e9ff51bd27052b4229a998"
    ],
    "submitted_order_ids": [
      "61aa1eb4f2e9ff51bd27052b4229a998"
    ],
    "orders": [
      {
        "order_id": "61aa1eb4f2e9ff51bd27052b4229a998",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 468468e59dc4ee94b5a2c0c5da79e4bc 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "91f1f76ed01471b8381be7cf66dc5619",
      "c8a4af0be858d7845052792eac2c03d7",
      "eb569e85c639321876a37822de05686a"
    ],
    "submitted_order_ids": [
      "91f1f76ed01471b8381be7cf66dc5619",
      "c8a4af0be858d7845052792eac2c03d7",
      "eb569e85c639321876a37822de05686a"
    ],
    "orders": [
      {
        "order_id": "91f1f76ed01471b8381be7cf66dc5619",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "c8a4af0be858d7845052792eac2c03d7",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "eb569e85c639321876a37822de05686a",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 15,
    "successful_calls": 15,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 5fc8bf28eec5253836d17a8fb1ed18da 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": false,
  "failure_reasons": [
    "REFERENCE_MISMATCH",
    "RUN_NOT_COMPLETED"
  ],
  "scores": {
    "plan_exact_match": false,
    "field_accuracy": 0.846154,
    "matched_fields": 11,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "3b50b6109aa5b7db4c695574ba4a4c41"
    ],
    "submitted_order_ids": [
      "3b50b6109aa5b7db4c695574ba4a4c41"
    ],
    "orders": [
      {
        "order_id": "3b50b6109aa5b7db4c695574ba4a4c41",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 9,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "pending_refund_cents",
            "expected": 5728,
            "actual": 0
          },
          {
            "field": "pending_refund_ids",
            "expected": [
              "703e5c8221bf248d3afcd4170a37d6b4"
            ],
            "actual": [
              "703e5c8221bf248d3afcd4170a37d6b4"
            ]
          }
        ]
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 17,
    "successful_calls": 17,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 3,
    "last_validation_valid": false,
    "validation_passed": false
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 479170a1ca62896400a0e197f6b2fdeb 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "2aa52c3a919e5d5f60d46050d53c39c2",
      "e398aec0ef1865846262935e2c7df8c0",
      "e5beee1b3623cdff90232bbbe6377dad"
    ],
    "submitted_order_ids": [
      "2aa52c3a919e5d5f60d46050d53c39c2",
      "e398aec0ef1865846262935e2c7df8c0",
      "e5beee1b3623cdff90232bbbe6377dad"
    ],
    "orders": [
      {
        "order_id": "2aa52c3a919e5d5f60d46050d53c39c2",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "e398aec0ef1865846262935e2c7df8c0",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "e5beee1b3623cdff90232bbbe6377dad",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [
      "384dad9488bd17041d976757283a00d4",
      "bede0f32adf6a83cc15ce7f7b53ce973"
    ],
    "submitted_unallocated_transaction_ids": [
      "bede0f32adf6a83cc15ce7f7b53ce973",
      "384dad9488bd17041d976757283a00d4"
    ]
  },
  "tool_metrics": {
    "executed_calls": 18,
    "successful_calls": 18,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 2,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 7f997d6ed7aa6422de146a5b31739cf0 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "21604e0c15c8f114bca8e058eb2916a3"
    ],
    "submitted_order_ids": [
      "21604e0c15c8f114bca8e058eb2916a3"
    ],
    "orders": [
      {
        "order_id": "21604e0c15c8f114bca8e058eb2916a3",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 3ddbe5aad5849a4d24754cdbc8498bc7 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "last_validation_call",
  "submission_present": true,
  "submission_validated": false,
  "failure_reasons": [
    "REFERENCE_MISMATCH",
    "RUN_NOT_COMPLETED"
  ],
  "scores": {
    "plan_exact_match": false,
    "field_accuracy": 0.257143,
    "matched_fields": 9,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "4e46514bdc98305a78f3435525422081",
      "9765fa7a50c9e516fdfbdde824404756",
      "f307504550c093e0aed31abfbeb87341"
    ],
    "submitted_order_ids": [
      "4e46514bdc98305a78f3435525422081",
      "9765fa7a50c9e516fdfbdde824404756",
      "f307504550c093e0aed31abfbeb87341"
    ],
    "orders": [
      {
        "order_id": "4e46514bdc98305a78f3435525422081",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 3,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "expected_cents",
            "expected": 16388,
            "actual": null
          },
          {
            "field": "received_cents",
            "expected": 16388,
            "actual": null
          },
          {
            "field": "refunded_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_cents",
            "expected": 16388,
            "actual": null
          },
          {
            "field": "collection_gap_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_vs_original_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_ids",
            "expected": [],
            "actual": null
          }
        ]
      },
      {
        "order_id": "9765fa7a50c9e516fdfbdde824404756",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 2,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "expected_cents",
            "expected": 17269,
            "actual": null
          },
          {
            "field": "received_cents",
            "expected": 17269,
            "actual": null
          },
          {
            "field": "refunded_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_cents",
            "expected": 17269,
            "actual": null
          },
          {
            "field": "collection_gap_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_vs_original_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "receipt_ids",
            "expected": [
              "9b428235e031091f996863791a3827a3"
            ],
            "actual": []
          },
          {
            "field": "pending_refund_ids",
            "expected": [],
            "actual": null
          }
        ]
      },
      {
        "order_id": "f307504550c093e0aed31abfbeb87341",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 3,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "expected_cents",
            "expected": 6100,
            "actual": null
          },
          {
            "field": "received_cents",
            "expected": 6100,
            "actual": null
          },
          {
            "field": "refunded_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_cents",
            "expected": 6100,
            "actual": null
          },
          {
            "field": "collection_gap_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_vs_original_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_ids",
            "expected": [],
            "actual": null
          }
        ]
      }
    ],
    "unallocated_exact": false,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": [
      "9b428235e031091f996863791a3827a3"
    ]
  },
  "tool_metrics": {
    "executed_calls": 25,
    "successful_calls": 25,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 7,
    "last_validation_valid": false,
    "validation_passed": false
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## d2b7626c6102419a57fc610c02142024 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "082242775a54782499f8320401414af7"
    ],
    "submitted_order_ids": [
      "082242775a54782499f8320401414af7"
    ],
    "orders": [
      {
        "order_id": "082242775a54782499f8320401414af7",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 9,
    "successful_calls": 9,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 434488fe8701e3af19135e318acc42ca 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "d9f21071ea6df6e4db1d04a2f709598a"
    ],
    "submitted_order_ids": [
      "d9f21071ea6df6e4db1d04a2f709598a"
    ],
    "orders": [
      {
        "order_id": "d9f21071ea6df6e4db1d04a2f709598a",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 8,
    "successful_calls": 8,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 57fa52b1095d682898df7fa9d77ec043 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "219069f4b05b20f21850188f54089c2c",
      "73f079675f874ac897ceb0ff87ba44c1",
      "f64298035450e84a38b26a1b2b21287d"
    ],
    "submitted_order_ids": [
      "219069f4b05b20f21850188f54089c2c",
      "73f079675f874ac897ceb0ff87ba44c1",
      "f64298035450e84a38b26a1b2b21287d"
    ],
    "orders": [
      {
        "order_id": "219069f4b05b20f21850188f54089c2c",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "73f079675f874ac897ceb0ff87ba44c1",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "f64298035450e84a38b26a1b2b21287d",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 16,
    "successful_calls": 16,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 8a91d6131c96cfd5abf66c6bd985f2f6 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "23d446a5054153284616805e6adee0ad"
    ],
    "submitted_order_ids": [
      "23d446a5054153284616805e6adee0ad"
    ],
    "orders": [
      {
        "order_id": "23d446a5054153284616805e6adee0ad",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 8,
    "successful_calls": 8,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## cffa67df53c4fdefeabe3a84dbe67ae1 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "03e63dfb3beb7bc87efb6ba6085df51b",
      "97e52f2a7242cfafe1eb270b8978dd9e",
      "a2fdded70acc1f7ef3bc36b434e7e934"
    ],
    "submitted_order_ids": [
      "03e63dfb3beb7bc87efb6ba6085df51b",
      "97e52f2a7242cfafe1eb270b8978dd9e",
      "a2fdded70acc1f7ef3bc36b434e7e934"
    ],
    "orders": [
      {
        "order_id": "03e63dfb3beb7bc87efb6ba6085df51b",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "97e52f2a7242cfafe1eb270b8978dd9e",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "a2fdded70acc1f7ef3bc36b434e7e934",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 13,
    "successful_calls": 13,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## bd5d5f9c3276a58df77a2419a5efad6c 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "2a1ca3d5bd78a7bb914711f3cb46b591"
    ],
    "submitted_order_ids": [
      "2a1ca3d5bd78a7bb914711f3cb46b591"
    ],
    "orders": [
      {
        "order_id": "2a1ca3d5bd78a7bb914711f3cb46b591",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 8,
    "successful_calls": 8,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 6d55f5c4bbf5103dbba06e87cac23b9c 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "25343818f100f1b4f35714ba55141d02",
      "461cb9ba7e3bf748ebf6f9f33658639f",
      "a81ee67fb909fa5ce8b33ef1e413248d"
    ],
    "submitted_order_ids": [
      "25343818f100f1b4f35714ba55141d02",
      "461cb9ba7e3bf748ebf6f9f33658639f",
      "a81ee67fb909fa5ce8b33ef1e413248d"
    ],
    "orders": [
      {
        "order_id": "25343818f100f1b4f35714ba55141d02",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "461cb9ba7e3bf748ebf6f9f33658639f",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "a81ee67fb909fa5ce8b33ef1e413248d",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 16,
    "successful_calls": 16,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 75216dd2720419476f3d29de0d924992 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "5156bf77e2f89073c8a4624ae0e6d83c"
    ],
    "submitted_order_ids": [
      "5156bf77e2f89073c8a4624ae0e6d83c"
    ],
    "orders": [
      {
        "order_id": "5156bf77e2f89073c8a4624ae0e6d83c",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 8,
    "successful_calls": 8,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 8cd876aedfccd2c3e723c499c8ca29ba 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [
    "REFERENCE_MISMATCH"
  ],
  "scores": {
    "plan_exact_match": false,
    "field_accuracy": 0.971429,
    "matched_fields": 34,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "0c2adc3ad8983c9d94d6f2158859b515",
      "a2521df763e5225f8c3242b024c9c172",
      "f20f222751a822660640a01ba93a785d"
    ],
    "submitted_order_ids": [
      "0c2adc3ad8983c9d94d6f2158859b515",
      "a2521df763e5225f8c3242b024c9c172",
      "f20f222751a822660640a01ba93a785d"
    ],
    "orders": [
      {
        "order_id": "0c2adc3ad8983c9d94d6f2158859b515",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "a2521df763e5225f8c3242b024c9c172",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 10,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "refund_ids",
            "expected": [],
            "actual": [
              "be433d30388a0f07ade485a43ec91fae"
            ]
          }
        ]
      },
      {
        "order_id": "f20f222751a822660640a01ba93a785d",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 17,
    "successful_calls": 17,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 330a87c29959c593780eacca69429c78 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "f54e11c44ac66e16fdb295eef1d3db8f"
    ],
    "submitted_order_ids": [
      "f54e11c44ac66e16fdb295eef1d3db8f"
    ],
    "orders": [
      {
        "order_id": "f54e11c44ac66e16fdb295eef1d3db8f",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## f18646ac434add104caf416811a73193 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "9e012c2519fc738b2de58b005cdb57d3"
    ],
    "submitted_order_ids": [
      "9e012c2519fc738b2de58b005cdb57d3"
    ],
    "orders": [
      {
        "order_id": "9e012c2519fc738b2de58b005cdb57d3",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## e77a7d0e9aa1818c036bbec6afafbcb6 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": null,
  "submission_present": false,
  "submission_validated": false,
  "failure_reasons": [
    "MISSING_STRUCTURED_SUBMISSION",
    "RUN_NOT_COMPLETED"
  ],
  "scores": {
    "plan_exact_match": false,
    "field_accuracy": 0.0,
    "matched_fields": 0,
    "total_fields": 35,
    "order_coverage_exact": false,
    "expected_order_ids": [
      "5dc6c81909d385e66729a3b7abc07130",
      "c6e942b5d07954188223e9ca7380d5f9",
      "e559c5076f02a533bcbd1d0f11da7bbd"
    ],
    "submitted_order_ids": [],
    "orders": [
      {
        "order_id": "5dc6c81909d385e66729a3b7abc07130",
        "submitted": false,
        "exact_match": false,
        "matched_fields": 0,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "expected_cents",
            "expected": 15902,
            "actual": null
          },
          {
            "field": "received_cents",
            "expected": 15902,
            "actual": null
          },
          {
            "field": "refunded_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_cents",
            "expected": 15902,
            "actual": null
          },
          {
            "field": "collection_gap_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_vs_original_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "receipt_ids",
            "expected": [
              "ccc3e96f38b80d65f875dc51423fcad7"
            ],
            "actual": null
          },
          {
            "field": "refund_ids",
            "expected": [],
            "actual": null
          },
          {
            "field": "pending_refund_ids",
            "expected": [],
            "actual": null
          },
          {
            "field": "review",
            "expected": false,
            "actual": null
          }
        ]
      },
      {
        "order_id": "c6e942b5d07954188223e9ca7380d5f9",
        "submitted": false,
        "exact_match": false,
        "matched_fields": 0,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "expected_cents",
            "expected": 8641,
            "actual": null
          },
          {
            "field": "received_cents",
            "expected": 8641,
            "actual": null
          },
          {
            "field": "refunded_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_cents",
            "expected": 8641,
            "actual": null
          },
          {
            "field": "collection_gap_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_vs_original_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "receipt_ids",
            "expected": [
              "0e8d7777a4afa12c3effc116119129f7"
            ],
            "actual": null
          },
          {
            "field": "refund_ids",
            "expected": [],
            "actual": null
          },
          {
            "field": "pending_refund_ids",
            "expected": [],
            "actual": null
          },
          {
            "field": "review",
            "expected": false,
            "actual": null
          }
        ]
      },
      {
        "order_id": "e559c5076f02a533bcbd1d0f11da7bbd",
        "submitted": false,
        "exact_match": false,
        "matched_fields": 0,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "expected_cents",
            "expected": 10757,
            "actual": null
          },
          {
            "field": "received_cents",
            "expected": 10757,
            "actual": null
          },
          {
            "field": "refunded_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "pending_refund_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_cents",
            "expected": 10757,
            "actual": null
          },
          {
            "field": "collection_gap_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "net_vs_original_cents",
            "expected": 0,
            "actual": null
          },
          {
            "field": "receipt_ids",
            "expected": [
              "6250ae32933a1a32402ca983fdbb2d47"
            ],
            "actual": null
          },
          {
            "field": "refund_ids",
            "expected": [],
            "actual": null
          },
          {
            "field": "pending_refund_ids",
            "expected": [],
            "actual": null
          },
          {
            "field": "review",
            "expected": false,
            "actual": null
          }
        ]
      }
    ],
    "unallocated_exact": false,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": null
  },
  "tool_metrics": {
    "executed_calls": 10,
    "successful_calls": 10,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 0,
    "last_validation_valid": null,
    "validation_passed": false
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 74a7fa70d9396ddf3d5ac116e84017da 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "cb2cf2f39f97ade4af52d72b30957af7"
    ],
    "submitted_order_ids": [
      "cb2cf2f39f97ade4af52d72b30957af7"
    ],
    "orders": [
      {
        "order_id": "cb2cf2f39f97ade4af52d72b30957af7",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [
      "76af93852df83383d010ed925c59f52e",
      "c3cd5786d2d69f4fb27d19cd0d0600ac"
    ],
    "submitted_unallocated_transaction_ids": [
      "76af93852df83383d010ed925c59f52e",
      "c3cd5786d2d69f4fb27d19cd0d0600ac"
    ]
  },
  "tool_metrics": {
    "executed_calls": 14,
    "successful_calls": 13,
    "tool_errors": 1,
    "tool_success_rate": 0.928571,
    "tool_error_codes": {
      "TRANSACTION_UNAVAILABLE": 1
    },
    "validation_calls": 6,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## c4f31b0cd50d13bde1a9b4eb712008dc 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "777491dbae329fbbac02b42eaba28ca1",
      "beb5c901d6610032752ae032a995b2c1",
      "ec56081b18edddf8846064c7947cf6df"
    ],
    "submitted_order_ids": [
      "777491dbae329fbbac02b42eaba28ca1",
      "beb5c901d6610032752ae032a995b2c1",
      "ec56081b18edddf8846064c7947cf6df"
    ],
    "orders": [
      {
        "order_id": "777491dbae329fbbac02b42eaba28ca1",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "beb5c901d6610032752ae032a995b2c1",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "ec56081b18edddf8846064c7947cf6df",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 13,
    "successful_calls": 13,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 30a7a37087ff15f5fc67b95c6eaba71e 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "fb99b43dfe70fcc3e93a87748bd4a508"
    ],
    "submitted_order_ids": [
      "fb99b43dfe70fcc3e93a87748bd4a508"
    ],
    "orders": [
      {
        "order_id": "fb99b43dfe70fcc3e93a87748bd4a508",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 9,
    "successful_calls": 9,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 1e9c2bdb06a0d03adfc9f4a70b9819b6 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "82c239b7e22c405455045158a40e6ac4",
      "9a490fae11ab66e7dfeb3d043c789989",
      "f7d2b681af640a2dabded625da66f2cd"
    ],
    "submitted_order_ids": [
      "82c239b7e22c405455045158a40e6ac4",
      "9a490fae11ab66e7dfeb3d043c789989",
      "f7d2b681af640a2dabded625da66f2cd"
    ],
    "orders": [
      {
        "order_id": "82c239b7e22c405455045158a40e6ac4",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "9a490fae11ab66e7dfeb3d043c789989",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "f7d2b681af640a2dabded625da66f2cd",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 17,
    "successful_calls": 17,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## d06f45da76c85fcfc23c4e286e2e14d6 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "d055c81580fd81094255ab1b3a3ead2d"
    ],
    "submitted_order_ids": [
      "d055c81580fd81094255ab1b3a3ead2d"
    ],
    "orders": [
      {
        "order_id": "d055c81580fd81094255ab1b3a3ead2d",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## d2b82257bd75cfa1b5ff7e950720c472 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "27da256dcbf3fde208e977b90f00ace4",
      "4516123a1e1a40f07f357d4a231438b3",
      "9752df65a5356741e6dcfb11b33f5ef8"
    ],
    "submitted_order_ids": [
      "27da256dcbf3fde208e977b90f00ace4",
      "4516123a1e1a40f07f357d4a231438b3",
      "9752df65a5356741e6dcfb11b33f5ef8"
    ],
    "orders": [
      {
        "order_id": "27da256dcbf3fde208e977b90f00ace4",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "4516123a1e1a40f07f357d4a231438b3",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "9752df65a5356741e6dcfb11b33f5ef8",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 14,
    "successful_calls": 14,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 8edf039760facb291bb29f04aa0bc78d 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "c9a0e4198b4331fba206c47367d14985"
    ],
    "submitted_order_ids": [
      "c9a0e4198b4331fba206c47367d14985"
    ],
    "orders": [
      {
        "order_id": "c9a0e4198b4331fba206c47367d14985",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 8,
    "successful_calls": 8,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 01b486c3b0d11490d9b3d0369b87ebd4 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "af5129b6e8a55a0eecdc2fc1d6b123f5"
    ],
    "submitted_order_ids": [
      "af5129b6e8a55a0eecdc2fc1d6b123f5"
    ],
    "orders": [
      {
        "order_id": "af5129b6e8a55a0eecdc2fc1d6b123f5",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 10,
    "successful_calls": 10,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 04e52fd7f0d95f9b37f1bc9759c00f0d 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [
    "REFERENCE_MISMATCH"
  ],
  "scores": {
    "plan_exact_match": false,
    "field_accuracy": 0.971429,
    "matched_fields": 34,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "240e00887dd032bf5547aa45017f01ca",
      "a2d4648245eef6c901ad5ef01bd05776",
      "d2fd0fc81f4bb24f895babec3940441c"
    ],
    "submitted_order_ids": [
      "240e00887dd032bf5547aa45017f01ca",
      "a2d4648245eef6c901ad5ef01bd05776",
      "d2fd0fc81f4bb24f895babec3940441c"
    ],
    "orders": [
      {
        "order_id": "240e00887dd032bf5547aa45017f01ca",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "a2d4648245eef6c901ad5ef01bd05776",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 10,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "refund_ids",
            "expected": [],
            "actual": [
              "f5dd34f5498eed376ebe67b0bee0d5bd"
            ]
          }
        ]
      },
      {
        "order_id": "d2fd0fc81f4bb24f895babec3940441c",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 12,
    "successful_calls": 12,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 77d7162fc3232d686b084d11504819d3 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "86dd9fde7d21c71a9f37fc9c5605d582"
    ],
    "submitted_order_ids": [
      "86dd9fde7d21c71a9f37fc9c5605d582"
    ],
    "orders": [
      {
        "order_id": "86dd9fde7d21c71a9f37fc9c5605d582",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 12a128e47de3108008b89af120c4d872 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "5220db424c855f3dccddf8e697404b3d",
      "6b3deaae63b5c952d0b6b49780f3cb1e",
      "b1016181b88640c419fbaa7552d84f19"
    ],
    "submitted_order_ids": [
      "5220db424c855f3dccddf8e697404b3d",
      "6b3deaae63b5c952d0b6b49780f3cb1e",
      "b1016181b88640c419fbaa7552d84f19"
    ],
    "orders": [
      {
        "order_id": "5220db424c855f3dccddf8e697404b3d",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "6b3deaae63b5c952d0b6b49780f3cb1e",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "b1016181b88640c419fbaa7552d84f19",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 16,
    "successful_calls": 16,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 6f4bb6548af752085cd0d16ac602d440 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "d913c273e334e70a8087b7b45919b612"
    ],
    "submitted_order_ids": [
      "d913c273e334e70a8087b7b45919b612"
    ],
    "orders": [
      {
        "order_id": "d913c273e334e70a8087b7b45919b612",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 10,
    "successful_calls": 10,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 73345cbf2c62fcbde7e5ebfc212ad29f 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "600b5b458dee67f0939aa87f1a12002a",
      "ae0bf20391ea71adfe11412ec3c115dd",
      "cc7650e043b6c851a1df8010c94271b5"
    ],
    "submitted_order_ids": [
      "600b5b458dee67f0939aa87f1a12002a",
      "ae0bf20391ea71adfe11412ec3c115dd",
      "cc7650e043b6c851a1df8010c94271b5"
    ],
    "orders": [
      {
        "order_id": "600b5b458dee67f0939aa87f1a12002a",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "ae0bf20391ea71adfe11412ec3c115dd",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "cc7650e043b6c851a1df8010c94271b5",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 16,
    "successful_calls": 16,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 68296c053f8f16b2ad8a6d0f86b3c06a 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "4527d0527f8b6c29babf732ef029aa9d"
    ],
    "submitted_order_ids": [
      "4527d0527f8b6c29babf732ef029aa9d"
    ],
    "orders": [
      {
        "order_id": "4527d0527f8b6c29babf732ef029aa9d",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 10,
    "successful_calls": 10,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## d2382b88ade3ed723fda39ea95ad50f5 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "5a6dcd66c8fd4f0aee2f12ee9f68ac33",
      "6acc43d1ce0c21bd1cd43e99f95f20ce",
      "dfe6aa2032a1365832760c3bcf47decc"
    ],
    "submitted_order_ids": [
      "5a6dcd66c8fd4f0aee2f12ee9f68ac33",
      "6acc43d1ce0c21bd1cd43e99f95f20ce",
      "dfe6aa2032a1365832760c3bcf47decc"
    ],
    "orders": [
      {
        "order_id": "5a6dcd66c8fd4f0aee2f12ee9f68ac33",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "6acc43d1ce0c21bd1cd43e99f95f20ce",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "dfe6aa2032a1365832760c3bcf47decc",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 15,
    "successful_calls": 15,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 4ac9079cd1a9a6e4f188c19fbab1a43a 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "1a87fc93a7491119fdc87820469fc230"
    ],
    "submitted_order_ids": [
      "1a87fc93a7491119fdc87820469fc230"
    ],
    "orders": [
      {
        "order_id": "1a87fc93a7491119fdc87820469fc230",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [
      "6b9384801d2c2bb580135e4ca91a2121",
      "dc11da847416b81571f9bce3976613bc"
    ],
    "submitted_unallocated_transaction_ids": [
      "dc11da847416b81571f9bce3976613bc",
      "6b9384801d2c2bb580135e4ca91a2121"
    ]
  },
  "tool_metrics": {
    "executed_calls": 13,
    "successful_calls": 11,
    "tool_errors": 2,
    "tool_success_rate": 0.846154,
    "tool_error_codes": {
      "TRANSACTION_UNAVAILABLE": 2
    },
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## a7e6681e1d9210bd8266050c2521dfda 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "0a140a714da19dab82b4e7495e21de60"
    ],
    "submitted_order_ids": [
      "0a140a714da19dab82b4e7495e21de60"
    ],
    "orders": [
      {
        "order_id": "0a140a714da19dab82b4e7495e21de60",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## fb0a91987e06dd6996b831fc7a3d9ed1 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "6e5fcbdfe71bcf65b74fa8f2e108a66b",
      "9e146c0567bc5079e21c5e93f5ce1465",
      "b5b3a42856257c544cfc6e0f25422f49"
    ],
    "submitted_order_ids": [
      "6e5fcbdfe71bcf65b74fa8f2e108a66b",
      "9e146c0567bc5079e21c5e93f5ce1465",
      "b5b3a42856257c544cfc6e0f25422f49"
    ],
    "orders": [
      {
        "order_id": "6e5fcbdfe71bcf65b74fa8f2e108a66b",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "9e146c0567bc5079e21c5e93f5ce1465",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "b5b3a42856257c544cfc6e0f25422f49",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 14,
    "successful_calls": 14,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 035929229afc58f1cf56283b97daecbd 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "cb41f218d36fd060d43afa76536cdc65"
    ],
    "submitted_order_ids": [
      "cb41f218d36fd060d43afa76536cdc65"
    ],
    "orders": [
      {
        "order_id": "cb41f218d36fd060d43afa76536cdc65",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## fe24f5375fed04e7472a53d33c16a262 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "1460e8ae18cb7b2df4a7a32ea1e2db4c",
      "5001b17327c1070c10b24a596a08dbe5",
      "c786c5b39afb79226a6e795f379ca454"
    ],
    "submitted_order_ids": [
      "1460e8ae18cb7b2df4a7a32ea1e2db4c",
      "5001b17327c1070c10b24a596a08dbe5",
      "c786c5b39afb79226a6e795f379ca454"
    ],
    "orders": [
      {
        "order_id": "1460e8ae18cb7b2df4a7a32ea1e2db4c",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "5001b17327c1070c10b24a596a08dbe5",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "c786c5b39afb79226a6e795f379ca454",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 13,
    "successful_calls": 13,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## ebe4143e309a9a9038e50351c7ab085c 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": false,
  "failure_reasons": [
    "REFERENCE_MISMATCH",
    "RUN_NOT_COMPLETED"
  ],
  "scores": {
    "plan_exact_match": false,
    "field_accuracy": 0.846154,
    "matched_fields": 11,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "ac2a107794046da089c19e04a1b40694"
    ],
    "submitted_order_ids": [
      "ac2a107794046da089c19e04a1b40694"
    ],
    "orders": [
      {
        "order_id": "ac2a107794046da089c19e04a1b40694",
        "submitted": true,
        "exact_match": false,
        "matched_fields": 9,
        "total_fields": 11,
        "mismatches": [
          {
            "field": "pending_refund_cents",
            "expected": 1974,
            "actual": 0
          },
          {
            "field": "pending_refund_ids",
            "expected": [
              "152580637a3328cbafb6879244a03a36"
            ],
            "actual": [
              "152580637a3328cbafb6879244a03a36"
            ]
          }
        ]
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 15,
    "successful_calls": 15,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 4,
    "last_validation_valid": false,
    "validation_passed": false
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 6ae2b64ff8bae46b5b50aa337ff5fcd2 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "442cd61d5182798d5c560bed001a7128",
      "6b528198aa9546088698af126dd556a8",
      "eb726c42f6975e880d18f40e0d9c6d58"
    ],
    "submitted_order_ids": [
      "442cd61d5182798d5c560bed001a7128",
      "6b528198aa9546088698af126dd556a8",
      "eb726c42f6975e880d18f40e0d9c6d58"
    ],
    "orders": [
      {
        "order_id": "442cd61d5182798d5c560bed001a7128",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "6b528198aa9546088698af126dd556a8",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "eb726c42f6975e880d18f40e0d9c6d58",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 14,
    "successful_calls": 14,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## d270f3bb50f36763edbe7164838994a0 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "bb672c3b97c843e1a9bc27d80c3485f7"
    ],
    "submitted_order_ids": [
      "bb672c3b97c843e1a9bc27d80c3485f7"
    ],
    "orders": [
      {
        "order_id": "bb672c3b97c843e1a9bc27d80c3485f7",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## c30f0286048da88d1ed30e915fb97033 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "05568981f684dbdfdbd94387197f09db",
      "12a0a5009450b47b3c0ff605f4ef7d76",
      "4fee26deba424ec67c7ee805f46e67f6"
    ],
    "submitted_order_ids": [
      "05568981f684dbdfdbd94387197f09db",
      "12a0a5009450b47b3c0ff605f4ef7d76",
      "4fee26deba424ec67c7ee805f46e67f6"
    ],
    "orders": [
      {
        "order_id": "05568981f684dbdfdbd94387197f09db",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "12a0a5009450b47b3c0ff605f4ef7d76",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "4fee26deba424ec67c7ee805f46e67f6",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 19,
    "successful_calls": 19,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 4,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## eb9a2829dc13548b19b940cb0ae39d0e 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "146173207a53ffefaf12936fa1f12251"
    ],
    "submitted_order_ids": [
      "146173207a53ffefaf12936fa1f12251"
    ],
    "orders": [
      {
        "order_id": "146173207a53ffefaf12936fa1f12251",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 884760a57d04feae53a54d836898f65f 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "d26be179d31afe33cbeda59a63e572e7"
    ],
    "submitted_order_ids": [
      "d26be179d31afe33cbeda59a63e572e7"
    ],
    "orders": [
      {
        "order_id": "d26be179d31afe33cbeda59a63e572e7",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 8,
    "successful_calls": 8,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 4c77bf5bb2f45b005286192ffad584f0 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "9c7bbd41dbcd97b7a5f011ac0e9ee4af",
      "a603abe457ff9c944ee0560d19a300af",
      "e506b6f49fdafa04ec3db04a81946ff0"
    ],
    "submitted_order_ids": [
      "9c7bbd41dbcd97b7a5f011ac0e9ee4af",
      "a603abe457ff9c944ee0560d19a300af",
      "e506b6f49fdafa04ec3db04a81946ff0"
    ],
    "orders": [
      {
        "order_id": "9c7bbd41dbcd97b7a5f011ac0e9ee4af",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "a603abe457ff9c944ee0560d19a300af",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "e506b6f49fdafa04ec3db04a81946ff0",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 18,
    "successful_calls": 18,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## e4687b3effc9622e2070c12b75a65212 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "e22985eca9017c22e75feca100883540"
    ],
    "submitted_order_ids": [
      "e22985eca9017c22e75feca100883540"
    ],
    "orders": [
      {
        "order_id": "e22985eca9017c22e75feca100883540",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 7,
    "successful_calls": 7,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "boundary",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 7ceb1db6f097025c0d80ec6faff76a88 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 35,
    "total_fields": 35,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "5409dcaf72eb5aabb706c90e61015a66",
      "59c22ae71b1673a5f0c6bb138645789d",
      "b4b3b4466fcbf99080909ff614905607"
    ],
    "submitted_order_ids": [
      "5409dcaf72eb5aabb706c90e61015a66",
      "59c22ae71b1673a5f0c6bb138645789d",
      "b4b3b4466fcbf99080909ff614905607"
    ],
    "orders": [
      {
        "order_id": "5409dcaf72eb5aabb706c90e61015a66",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "59c22ae71b1673a5f0c6bb138645789d",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      },
      {
        "order_id": "b4b3b4466fcbf99080909ff614905607",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 16,
    "successful_calls": 16,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "basic",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```


## 71bf919b9f8768e6932b17b6233317c3 差异明细

```json
{
  "status": "scored",
  "grading_version": "structured-plan-exact-v1",
  "accuracy_definition": "结构化对账方案整题精确匹配率：订单覆盖、7项金额、收款/退款/待退款交易归属、复核标记和未分配交易全部正确，且正常返回最终文本；缺失提交计失败。不自动评分中文叙述、证据引用、复核理由及缺失字段说明。",
  "submission_source": "final_json",
  "submission_present": true,
  "submission_validated": true,
  "failure_reasons": [],
  "scores": {
    "plan_exact_match": true,
    "field_accuracy": 1.0,
    "matched_fields": 13,
    "total_fields": 13,
    "order_coverage_exact": true,
    "expected_order_ids": [
      "6ec35ea1eb047624fb828389a8c09c88"
    ],
    "submitted_order_ids": [
      "6ec35ea1eb047624fb828389a8c09c88"
    ],
    "orders": [
      {
        "order_id": "6ec35ea1eb047624fb828389a8c09c88",
        "submitted": true,
        "exact_match": true,
        "matched_fields": 11,
        "total_fields": 11,
        "mismatches": []
      }
    ],
    "unallocated_exact": true,
    "expected_unallocated_transaction_ids": [],
    "submitted_unallocated_transaction_ids": []
  },
  "tool_metrics": {
    "executed_calls": 9,
    "successful_calls": 9,
    "tool_errors": 0,
    "tool_success_rate": 1.0,
    "tool_error_codes": {},
    "validation_calls": 1,
    "last_validation_valid": true,
    "validation_passed": true
  },
  "reference": {
    "split": "val",
    "category": "cross_tool",
    "rule_version": "brl-reconciliation-v1",
    "sha256": "556bbaaafeff8706f02d4ff1dbb8a21178b09d6816a979c586d70f98a19f3253"
  },
  "submission_contract_requested": true,
  "post_run_only": true,
  "natural_language_report_scored": false
}
```

