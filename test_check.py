import numpy as np
from code import calculate


def run_tests():
    # 1. 测试官方示例输入 [0..8]
    res = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])

    expected_keys = [
        "mean",
        "variance",
        "standard deviation",
        "max",
        "min",
        "sum",
    ]
    assert list(res.keys()) == expected_keys, f"字典键名不对: {list(res.keys())}"

    # 检查每个键对应的值都是 list，且内部轴向列表也都是原生 list
    for k, v in res.items():
        assert isinstance(v, list), f"{k} 的值不是 list"
        assert isinstance(v[0], list) and isinstance(v[1], list), f"{k} 的 axis1/axis2 必须是 list"
        assert not isinstance(v[2], np.ndarray), f"{k} 的 flattened 不能是 numpy array"

    assert res["mean"] == [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0]
    assert np.allclose(res["variance"][0], [6.0, 6.0, 6.0])
    assert np.allclose(res["variance"][1], [0.6666666666666666] * 3)
    assert np.isclose(res["variance"][2], 6.666666666666667)

    assert np.allclose(res["standard deviation"][0], [2.449489742783178] * 3)
    assert np.allclose(res["standard deviation"][1], [0.816496580927726] * 3)
    assert np.isclose(res["standard deviation"][2], 2.581988897471611)

    assert res["max"] == [[6.0, 7.0, 8.0], [2.0, 5.0, 8.0], 8.0] or res["max"] == [[6, 7, 8], [2, 5, 8], 8]
    assert res["min"] == [[0.0, 1.0, 2.0], [0.0, 3.0, 6.0], 0.0] or res["min"] == [[0, 1, 2], [0, 3, 6], 0]
    assert res["sum"] == [[9.0, 12.0, 15.0], [3.0, 12.0, 21.0], 36.0] or res["sum"] == [[9, 12, 15], [3, 12, 21], 36]

    # 2. 测试元素不足 9 个时是否抛出指定 ValueError
    try:
        calculate([1, 2, 3, 4, 5])
        assert False, "少于 9 个元素时应该抛出 ValueError"
    except ValueError as e:
        assert str(e) == "List must contain nine numbers.", f"报错信息不对: {e}"

    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    run_tests()
