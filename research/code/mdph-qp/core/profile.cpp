// The cert policy consumes a previously computed residual. No solver or BLAS call.
#include <pybind11/numpy.h>
#include <pybind11/pybind11.h>

#include <algorithm>
#include <cmath>
#include <cstdint>
#include <stdexcept>
#include <string>

namespace py = pybind11;

namespace {
const double* vector_data(const py::array& x, py::ssize_t size, const char* name) {
    if (x.ndim() != 1 || x.size() != size ||
        !x.dtype().is(py::dtype::of<double>()) || !(x.flags() & py::array::c_style) ||
        reinterpret_cast<std::uintptr_t>(x.data()) % alignof(double) != 0) {
        throw std::invalid_argument(std::string(name) +
            " must be an aligned contiguous float64 vector of the expected length");
    }
    return static_cast<const double*>(x.data());
}

// Compensated sum with constant storage. Do not compile with fast-math.
struct Sum {
    double value = 0.0;
    double correction = 0.0;
    void add(double term) {
        const double delta = term - correction;
        const double next = value + delta;
        correction = (next - value) - delta;
        value = next;
    }
};

py::tuple cert_step(const py::array& w, const py::array& r, const py::array& sqrt_m,
                    const py::array& ah, const py::array& lo, const py::array& hi,
                    const py::array& weights, double prev, double cap) {
    const auto size = w.size();
    const auto rows = ah.size();
    if (size <= rows || !(1.6 <= prev && prev <= 3.8 && 1.6 <= cap && cap <= 3.8))
        throw std::invalid_argument("expected a positive primal dimension and prev, cap in [1.6, 3.8]");

    const auto* state = vector_data(w, size, "w");
    const auto* residual = vector_data(r, size, "r");
    const auto* metric = vector_data(sqrt_m, size, "sqrt_m");
    const auto* activity = vector_data(ah, rows, "ah");
    const auto* lower = vector_data(lo, rows, "lo");
    const auto* upper = vector_data(hi, rows, "hi");
    const auto* weight = vector_data(weights, rows, "weights");

    py::array_t<double> result(size);
    auto* out = result.mutable_data();
    Sum energy, numerator;
    double eta = 0.0, alpha = 1.6;
    {
        // All Python objects stay alive. Only raw pointers are used without the GIL.
        py::gil_scoped_release release;
        for (py::ssize_t i = 0; i < size; ++i) {
            if (!std::isfinite(state[i]) || !std::isfinite(residual[i]) ||
                !std::isfinite(metric[i]) || metric[i] <= 0.0)
                throw std::invalid_argument("invalid state, residual or metric");
            const double mr = metric[i] * residual[i];
            energy.add(mr * mr);
        }
        if (!std::isfinite(energy.value))
            throw std::overflow_error("non-finite weighted residual energy");

        for (py::ssize_t j = 0; j < rows; ++j) {
            const double l = lower[j], u = upper[j], a = activity[j], v = weight[j];
            if (!(l <= u) || (std::isinf(l) && l > 0) || (std::isinf(u) && u < 0) ||
                !std::isfinite(a) || !std::isfinite(v) || v < 0.0)
                throw std::invalid_argument("invalid activity, bounds or certificate weights");
            if (energy.value > 0.0 && v > 0.0) {
                const double diff = a - std::clamp(a, l, u);
                numerator.add(diff * (v * diff));
            }
        }
        if (energy.value > 0.0) eta = numerator.value / energy.value;
        if (!std::isfinite(eta)) throw std::overflow_error("non-finite certificate");
        alpha = std::min({cap, 1.6 + eta, prev + 0.20});
        for (py::ssize_t i = 0; i < size; ++i) {
            out[i] = state[i] - alpha * residual[i];
            if (!std::isfinite(out[i])) throw std::overflow_error("non-finite next state");
        }
    }
    return py::make_tuple(std::move(result), energy.value, eta, alpha);
}
}  // namespace

PYBIND11_MODULE(_mdph_native, m) {
    m.def("cert_step", &cert_step, py::arg("w").noconvert(), py::arg("r").noconvert(),
          py::arg("sqrt_m").noconvert(), py::arg("ah").noconvert(),
          py::arg("lo").noconvert(), py::arg("hi").noconvert(),
          py::arg("weights").noconvert(), py::arg("prev").noconvert() = 1.6,
          py::arg("cap").noconvert() = 3.2,
          "Return (next_state, energy, eta, alpha). Inputs must stay unchanged until return.");
}
