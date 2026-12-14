#include <Python.h>

#if defined(__aarch64__) || defined(_M_ARM64)
#include <stdint.h>

#ifdef _MSC_VER
#include <intrin.h>
#include <arm64intr.h>
#endif

#define FPCR_FZ  (1ULL << 24)
#define FPCR_AH  (1ULL << 1)
#define FPCR_FIZ (1ULL << 0)

static uint64_t read_fpcr(void)
{
#ifdef _MSC_VER
  return _ReadStatusReg(ARM64_FPCR);
#else
  uint64_t fpcr;
  __asm__ volatile("mrs %0, fpcr" : "=r"(fpcr));
  return fpcr;
#endif
}

static void write_fpcr(uint64_t fpcr)
{
#ifdef _MSC_VER
  _WriteStatusReg(ARM64_FPCR, fpcr);
#else
  __asm__ volatile("msr fpcr, %0" : : "r"(fpcr));
#endif
}

/* FZ normally flushes both inputs and results. With alternate handling
   already enabled, FIZ controls inputs independently. Leave AH alone. */
static PyObject* set_daz(PyObject* self, PyObject* unused)
{
  uint64_t fpcr = read_fpcr();
  /* An inherited FIZ can already flush inputs without flushing results. */
  if (!(fpcr & FPCR_FIZ))
    write_fpcr(fpcr | ((fpcr & FPCR_AH) ? FPCR_FIZ : FPCR_FZ));
  Py_RETURN_NONE;
}

static PyObject* unset_daz(PyObject* self, PyObject* unused)
{
  uint64_t fpcr = read_fpcr();
  uint64_t mask = (fpcr & FPCR_AH) ? FPCR_FIZ : (FPCR_FIZ | FPCR_FZ);
  write_fpcr(fpcr & ~mask);
  Py_RETURN_NONE;
}

static PyObject* set_ftz(PyObject* self, PyObject* unused)
{
  write_fpcr(read_fpcr() | FPCR_FZ);
  Py_RETURN_NONE;
}

static PyObject* unset_ftz(PyObject* self, PyObject* unused)
{
  write_fpcr(read_fpcr() & ~FPCR_FZ);
  Py_RETURN_NONE;
}

#else
#include <xmmintrin.h>

static PyObject* set_daz(void)
{
  unsigned int mxcsr = _mm_getcsr();
  mxcsr |= (1<<6);
  _mm_setcsr(mxcsr);
  Py_INCREF(Py_None);
  return Py_None;
}

static PyObject* set_ftz(void)
{
  unsigned int mxcsr = _mm_getcsr();
  mxcsr |= (1<<15);
  _mm_setcsr(mxcsr);
  Py_INCREF(Py_None);
  return Py_None;
}

static PyObject* unset_daz(void)
{
  unsigned int mxcsr = _mm_getcsr();
  mxcsr &= ~(1<<6);
  _mm_setcsr(mxcsr);
  Py_INCREF(Py_None);
  return Py_None;
}

static PyObject* unset_ftz(void)
{
  unsigned int mxcsr = _mm_getcsr();
  mxcsr &= ~(1<<15);
  _mm_setcsr(mxcsr);
  Py_INCREF(Py_None);
  return Py_None;
}
#endif

static PyMethodDef methods[] = {
  {"set_ftz", (PyCFunction)set_ftz, METH_NOARGS, 0},
  {"set_daz", (PyCFunction)set_daz, METH_NOARGS, 0},
  {"unset_ftz", (PyCFunction)unset_ftz, METH_NOARGS, 0},
  {"unset_daz", (PyCFunction)unset_daz, METH_NOARGS, 0},
  {NULL, NULL, 0, NULL}
};


#if PY_MAJOR_VERSION >= 3
static struct PyModuleDef module = {
  PyModuleDef_HEAD_INIT,
  "_core",
  NULL,
  -1,
  methods,
  NULL,
  NULL,
  NULL
};

PyMODINIT_FUNC PyInit__core(void)
{
  return PyModule_Create(&module);
}
#else
PyMODINIT_FUNC init_core(void)
{
  Py_InitModule("_core", methods);
}
#endif
